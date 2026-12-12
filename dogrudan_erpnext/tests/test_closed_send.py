"""A document closed to e-document sending is refused before it is numbered or queued."""

from unittest.mock import MagicMock, patch

import frappe
from frappe.tests import UnitTestCase

from dogrudan_erpnext import direct


def source(**values):
    doc = MagicMock(docstatus=1, company="ABC Ltd.", doctype="Sales Invoice", is_return=0)
    doc.name = "SI-1"
    data = {"ebelge_closed": 0, "is_opening": "No", "is_return": 0, **values}
    doc.get.side_effect = lambda key, default=None: data.get(key, default)
    return doc


class TestClosedSend(UnitTestCase):
    def test_closed_or_opening_is_refused_before_numbering(self):
        for values in ({"ebelge_closed": 1}, {"is_opening": "Yes"}):
            with (
                patch.object(direct, "sends_directly", return_value=True),
                patch.object(direct.frappe, "get_doc", return_value=source(**values)),
                patch("trebelge.series.document_type", return_value="e-Fatura"),
                patch.object(direct, "_queue") as queue,
                self.assertRaisesRegex(frappe.ValidationError, "kapalı"),
            ):
                direct.send_sales_invoice("SI-1")
            queue.assert_not_called()

    def test_an_open_document_goes_on(self):
        with (
            patch.object(direct, "sends_directly", return_value=True),
            patch.object(direct.frappe, "get_doc", return_value=source()),
            patch("trebelge.series.document_type", return_value="e-Fatura"),
            patch.object(direct, "_queue", return_value="R-1") as queue,
        ):
            self.assertEqual(direct.send_sales_invoice("SI-1"), "R-1")
        queue.assert_called_once()
