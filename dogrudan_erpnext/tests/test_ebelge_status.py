"""The direct sending record reports its status to the ERPNext document (trebelge.ebelge_status)."""

from frappe.tests import UnitTestCase

from dogrudan_erpnext import hooks


class TestEbelgeStatus(UnitTestCase):
    def test_the_sending_record_is_followed(self):
        self.assertEqual(hooks.doc_events["TR GIB Dogrudan Gonderim"]["on_change"], "trebelge.ebelge_status.follow")
