"""Bootstrap platform administrator accounts from server configuration."""
import logging
import secrets
import time
from uuid import uuid4

from sqlalchemy import select, text, update
from sqlalchemy.exc import IntegrityError
from .identity_models import Invitation, Store, User
from .mailer import send_activation_link
from .security import audit, identity_db
from .security_primitives import config, email_address, token_hash

logger = logging.getLogger("uvicorn.error")


def bootstrap_configured_admin():
    bootstrap_primary = config("SMARTSERVE_BOOTSTRAP_ADMIN", "false").lower() == "true"
    additional = config("SMARTSERVE_ADDITIONAL_PLATFORM_ADMIN_EMAIL").strip()
    if not bootstrap_primary and not additional:
        return
    primary = email_address(config("SMARTSERVE_PLATFORM_ADMIN_EMAIL"))
    origin = config("SMARTSERVE_PUBLIC_ORIGIN").rstrip("/")
    if not origin.startswith("https://"):
        raise RuntimeError("Automatic admin bootstrap requires an HTTPS public origin")
    if bootstrap_primary:
        provision_admin(primary, primary, origin)
    if additional:
        additional = email_address(additional)
        if additional != primary:
            provision_admin(additional, primary, origin)


def provision_admin(email, primary_email, origin):
    with identity_db() as db:
        # Serialize bootstrap across workers using the control-plane row created at startup.
        db.execute(select(Store.id).where(Store.id == "legacy").with_for_update()).scalar_one()
        user = db.scalar(select(User).where(User.email == email).with_for_update())
        if user and not user.platform_admin:
            if email == primary_email:
                raise RuntimeError("A business account already uses the configured admin email; no automatic escalation is allowed")
            logger.warning("Additional platform administrator setup skipped because the address already belongs to a business account")
            return
        if email == primary_email:
            if not user and db.scalar(select(User.id).where(User.platform_admin.is_(True)).limit(1)):
                raise RuntimeError("Configured admin email does not match the existing administrator; automatic reassignment is forbidden")
        elif not db.scalar(select(User.id).where(User.email == primary_email, User.platform_admin.is_(True), User.active.is_(True))):
            logger.warning("Additional platform administrator setup requires the existing primary administrator")
            return

        if user:
            if not user.active:
                return
            if user.password_hash:
                if email != primary_email:
                    logger.info("Additional platform administrator account is already activated")
                return
            outstanding = db.scalar(select(Invitation).where(Invitation.user_id == user.id, Invitation.consumed.is_(False), Invitation.expires_at > time.time()))
            if outstanding:
                if email != primary_email:
                    logger.info("Additional platform administrator already has a pending activation invitation")
                return
        else:
            if email != primary_email:
                # Existing databases still have the partial unique index from single-admin deployments.
                db.execute(text("DROP INDEX IF EXISTS uq_single_platform_admin"))
            user = User(id=uuid4().hex, email=email, name="Platform administrator", platform_admin=True,
                        active=True, mfa_required=True, created_at=time.time())
            db.add(user)
            try:
                db.flush()
            except IntegrityError:
                db.rollback()
                if email == primary_email:
                    raise
                logger.warning("Additional platform administrator setup encountered an account conflict")
                return
        db.execute(update(Invitation).where(Invitation.user_id == user.id).values(consumed=True))
        raw = secrets.token_urlsafe(48)
        db.add(Invitation(token_hash=token_hash(raw), user_id=user.id, expires_at=time.time() + 86400, consumed=False))
        try:
            send_activation_link(email, origin + "/activate#" + raw)
        except Exception:
            if email == primary_email:
                raise
            db.rollback()
            logger.warning("Additional platform administrator activation email could not be sent")
            return
        audit(db, "configured_admin_invitation_emailed", user.id)
        db.commit()
        if email != primary_email:
            logger.info("Additional platform administrator created and activation email sent")
