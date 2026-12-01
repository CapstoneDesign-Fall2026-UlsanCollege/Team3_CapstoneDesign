"""Reconcile owner sales reports with receipts in three isolated test workspaces."""

from pathlib import Path
import os
import secrets
import subprocess
import sys
from tempfile import TemporaryDirectory


def reconcile():
    from security_acceptance import TestClient, activate, app, check, latest_mail, post
    from manage_security import bootstrap

    scenarios = (
        ("Cafe", "cafe", "takeaway", "takeaway", "Espresso", 2, 6000, {"Espresso beans": (1000, 964, "g")}),
        ("Retail", "retail", "in_store", "in_store", "Cotton T-shirt", 1, 19000, {"T-shirt stock": (40, 39, "pcs")}),
        ("Repair", "repair", "jobs", "service", "Repair diagnosis", 1, 15000, {}),
    )
    with TestClient(app) as public:
        workspaces = {}
        for name, kind, mode, *_ in scenarios:
            email = f"{kind}@example.test"
            created = post(public, "/auth/register", {"business_name": name, "email": email})
            check(f"{name} signup sends activation", 202, created.status_code)
            owner, _ = activate(latest_mail(email, "activation_url"), email)
            session = owner.get("/auth/session").json()
            check(f"{name} opens its assigned workspace", True, session["authenticated"])
            check(f"{name} has exactly one owner membership", [(name, "owner")],
                  [(store["name"], store["role"]) for store in session["businesses"]])
            check(f"{name} setup", 200, post(owner, "/owner/business/setup", {
                "name": name, "business_type": kind, "operation_mode": mode, "catalog_action": "samples",
            }).status_code)
            workspaces[name] = (owner, session["businesses"][0]["id"])
            print(f"{name}: owner activated with test-outbox MFA; assigned workspace opened")

        invitation = Path(os.environ["SMARTSERVE_LOCAL_DATA"]) / "admin-activation.txt"
        bootstrap(invitation)
        link = next(line for line in invitation.read_text().splitlines() if "/activate#" in line)
        admin, _ = activate(link, "admin@example.test")
        invited = post(admin, "/platform/invitations", {
            "email": "second-owner@example.test", "name": "Second owner",
            "role": "owner", "store_id": workspaces["Cafe"][1],
        })
        check("admin invites a second café owner", 200, invited.status_code)
        second_owner, _ = activate(invited.json()["activation_url"], "second-owner@example.test")
        check("invited owner selected assigned café", workspaces["Cafe"][1],
              second_owner.get("/auth/session").json()["store_id"])
        denied = post(second_owner, "/auth/switch-business", {"store_id": workspaces["Retail"][1]})
        check("invited owner cannot switch to retail", 403, denied.status_code)
        print(f"Invited café owner: activation and MFA passed; retail switch HTTP {denied.status_code}")

        reports = {}
        for name, _, _, order_type, item_name, quantity, total, stock_changes in scenarios:
            owner, _ = workspaces[name]
            menu = get(owner, "/menu")
            item = next(item for item in menu if item["name"] == item_name)
            before = inventory(owner)
            payload = {"order_type": order_type, "items": [{"menu_item_id": item["id"], "quantity": quantity}]}
            if order_type == "service":
                response = post(owner, "/owner/work", {"kind": "job", "title": item_name, "customer": "Test customer"})
                check("repair job created", 201, response.status_code)
                payload["ticket_id"] = response.json()["id"]
            created = post(owner, "/orders", payload)
            check(f"{name} order created", 201, created.status_code)
            order_id = created.json()["id"]
            check(f"{name} open order excluded from daily sales", 0, get(owner, "/dashboard/sales")["paid_orders"])
            if name == "Cafe":
                other, _ = workspaces["Retail"]
                denied_order = other.get(f"/orders/{order_id}")
                check("retail owner cannot read café order", 404, denied_order.status_code)
                print(f"Retail owner reading café order: HTTP {denied_order.status_code}")
            paid = post(owner, f"/orders/{order_id}/pay", {"method": "cash"})
            check(f"{name} payment", 200, paid.status_code)
            receipt = get(owner, f"/orders/{order_id}")
            check(f"{name} receipt", (order_id, "paid", "cash", total),
                  (receipt["id"], receipt["status"], receipt["payment_method"], receipt["total"]))
            check(f"{name} receipt lines", [(item_name, quantity)],
                  [(line["name"], line["quantity"]) for line in receipt["items"]])
            report = get(owner, "/dashboard/sales")
            check(f"{name} daily report", ("Asia/Seoul", 1, total, [receipt]),
                  (report["timezone"], report["paid_orders"], report["sales_total"], report["recent_sales"]))
            reports[name] = report
            after = inventory(owner)
            expected_inventory = dict(before)
            for ingredient, (opening, closing, unit) in stock_changes.items():
                check(f"{name} opening {ingredient}", (opening, unit), before[ingredient])
                expected_inventory[ingredient] = (closing, unit)
            check(f"{name} stock after payment", expected_inventory, after)
            print(f"{name}: {report['date']} KST, receipt #{order_id} {item_name} x{quantity} "
                  f"KRW {receipt['total']:g}, daily sales KRW {report['sales_total']:g}, paid orders {report['paid_orders']}")
            for ingredient in stock_changes:
                print(f"  {ingredient}: {before[ingredient][0]:g} -> {after[ingredient][0]:g} {after[ingredient][1]}")
            if order_type == "service":
                ticket = next(ticket for ticket in get(owner, "/owner/work") if ticket["id"] == payload["ticket_id"])
                check("repair completion and linked order", ("completed", order_id), (ticket["status"], ticket["order_id"]))
                print(f"  Repair ticket #{ticket['id']}: {ticket['status']}; inventory unchanged")
        for name, (owner, _) in workspaces.items():
            check(f"{name} report remains isolated", reports[name], get(owner, "/dashboard/sales"))
        check("invited owner sees the café report", reports["Cafe"], get(second_owner, "/dashboard/sales"))
        print("PASS: each report stayed isolated after all three payments; both cafe owners saw the same report")


def get(client, path):
    response = client.get(path)
    response.raise_for_status()
    return response.json()


def inventory(client):
    return {row["name"]: (row["stock_quantity"], row["unit"]) for row in get(client, "/inventory")}


def run():
    # A child process closes all SQLite handles before the temporary directory is removed.
    backend = Path(__file__).resolve().parents[2] / "smartserve-pos" / "backend"
    with TemporaryDirectory(prefix="smartserve-week13-") as temp:
        directory = Path(temp)
        env = dict(os.environ, SMARTSERVE_ENV="test", RENDER="false", PYTHONUTF8="1",
                   DATABASE_URL=f"sqlite:///{(directory / 'identity.db').as_posix()}",
                   SMARTSERVE_LOCAL_DATA=str(directory / "private"),
                   SMARTSERVE_TEST_MAIL_OUTBOX=str(directory / "outbox"),
                   SMARTSERVE_AUTH_SECRET=secrets.token_urlsafe(48),
                   SMARTSERVE_BOOTSTRAP_ADMIN="false",
                   SMARTSERVE_PLATFORM_ADMIN_EMAIL="admin@example.test",
                   SMARTSERVE_PUBLIC_ORIGIN="http://testserver",
                   PYTHONPATH=os.pathsep.join((str(backend), str(Path(__file__).resolve().parent))))
        return subprocess.call([sys.executable, "-B", "-c", "from verify_owner_sales import reconcile; reconcile()"],
                               cwd=backend, env=env)


if __name__ == "__main__":
    sys.exit(run())
