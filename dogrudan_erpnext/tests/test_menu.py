import json
from pathlib import Path

import frappe
from frappe.modules import scrub
from frappe.tests import IntegrationTestCase

APP = Path(frappe.get_app_path("dogrudan_erpnext"))
SIDEBAR = APP / "dogrudan_erpnext/sidebar/dogrudan_entegrasyon/dogrudan_entegrasyon.json"
DOCK = APP / "dock/dogrudan_erpnext/dogrudan_erpnext.json"


def _exists(doctype: str, name: str) -> bool:
    """In the site, or defined in an app's files (for an app not installed on the test site)."""
    if frappe.db.exists(doctype, name):
        return True
    folder = {"DocType": "doctype", "Page": "page", "Workspace": "workspace"}.get(doctype)
    return bool(folder) and any(APP.glob(f"*/{folder}/{scrub(name)}/{scrub(name)}.json"))


class TestMenu(IntegrationTestCase):
    def test_every_menu_entry_opens_something_that_exists(self):
        """A renamed or removed DocType/page must not leave a dead menu entry."""
        items = json.loads(SIDEBAR.read_text())["items"]
        for item in items:
            if item["type"] != "Link":
                continue
            with self.subTest(item=item["label"]):
                doctype = "Page" if item["link_type"] == "Page" else item["link_type"]
                self.assertTrue(_exists(doctype, item["link_to"]), item["link_to"])

    def test_the_rail_opens_the_menu(self):
        sidebar = json.loads(SIDEBAR.read_text())["name"]
        self.assertIn(sidebar, [item["link_to"] for item in json.loads(DOCK.read_text())["items"]])
