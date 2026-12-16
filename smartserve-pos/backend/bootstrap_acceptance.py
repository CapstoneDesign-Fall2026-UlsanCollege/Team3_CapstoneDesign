import json
import os
from pathlib import Path
import time
from uuid import uuid4

if os.getenv("SMARTSERVE_ENV") != "test":
    raise RuntimeError("Isolated test settings required")

from fastapi.testclient import TestClient
from sqlalchemy import select, text
from app.bootstrap import bootstrap_configured_admin
from app.main import app
from app.identity_models import Invitation, User
from app.security import identity_db
from app.security_primitives import PASSWORDS
from app.tenancy import initialize_identity

initialize_identity()
with identity_db() as db:
    db.execute(text("CREATE UNIQUE INDEX uq_single_platform_admin ON security_users (platform_admin) WHERE platform_admin = 1"))
    db.commit()


def messages_for(email, field):
    return [message[field] for path in outbox.glob("*.json") if (message := json.loads(path.read_text()))["to"] == email and field in message]


bootstrap_configured_admin()
outbox = Path(os.environ["SMARTSERVE_TEST_MAIL_OUTBOX"])
messages = [json.loads(path.read_text()) for path in outbox.glob("*.json")]
assert len(messages) == 1 and messages[0]["to"] == "admin@example.test"
assert messages[0]["activation_url"].startswith("https://test.example/activate#")
bootstrap_configured_admin()
assert len(list(outbox.glob("*.json"))) == 1
os.environ["SMARTSERVE_PLATFORM_ADMIN_EMAIL"] = "other@example.test"
try:
    bootstrap_configured_admin()
    raise AssertionError("Administrator reassignment must fail")
except RuntimeError:
    pass
os.environ["SMARTSERVE_PLATFORM_ADMIN_EMAIL"] = "admin@example.test"
with identity_db() as db:
    invitation = db.scalars(select(Invitation)).one()
    invitation.expires_at = time.time() - 1
    db.commit()
bootstrap_configured_admin()
assert len(list(outbox.glob("*.json"))) == 2
with identity_db() as db:
    user = db.scalars(select(User)).one()
    assert user.email == "admin@example.test" and user.platform_admin
    user.password_hash = PASSWORDS.hash("A-test-passphrase-1234")
    db.commit()
bootstrap_configured_admin()
assert len(list(outbox.glob("*.json"))) == 2

existing_account = "business@example.test"
with identity_db() as db:
    db.add(User(id=uuid4().hex, email=existing_account, name="Business account", platform_admin=False, created_at=time.time()))
    db.commit()
os.environ["SMARTSERVE_ADDITIONAL_PLATFORM_ADMIN_EMAIL"] = existing_account
bootstrap_configured_admin()
with identity_db() as db:
    assert not db.scalar(select(User).where(User.email == existing_account)).platform_admin
assert not messages_for(existing_account, "activation_url")

additional = "additional@example.test"
os.environ["SMARTSERVE_ADDITIONAL_PLATFORM_ADMIN_EMAIL"] = additional
bootstrap_configured_admin()
bootstrap_configured_admin()
with identity_db() as db:
    assert set(db.scalars(select(User.email).where(User.platform_admin.is_(True)))) == {"admin@example.test", additional}
activation, = messages_for(additional, "activation_url")

password = "A-test-passphrase-1234"


def complete_mfa(client, email):
    assert client.get("/platform/businesses").status_code == 401
    session = client.get("/auth/session").json()
    code, = messages_for(email, "code")
    assert client.post("/auth/mfa/verify", json={"code": code}, headers={"X-CSRF-Token": session["csrf_token"]}).status_code == 200
    assert client.get("/platform/businesses").status_code == 200


with TestClient(app) as second:
    result = second.post("/auth/activate", json={"name": "Second admin", "password": password, "token": activation.split("#", 1)[1]})
    assert result.status_code == 200
    complete_mfa(second, additional)
    with TestClient(app) as primary:
        assert primary.post("/auth/login", json={"email": "admin@example.test", "password": password}).status_code == 200
        complete_mfa(primary, "admin@example.test")
        del os.environ["SMARTSERVE_ADDITIONAL_PLATFORM_ADMIN_EMAIL"]
        assert second.get("/platform/businesses").status_code == 401
        assert primary.get("/platform/businesses").status_code == 200

print("PASS: primary and additional admin activation, mandatory MFA, and removal from the configured allowlist")
