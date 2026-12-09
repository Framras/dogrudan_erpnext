# Copyright (c) 2026, Framras AS and contributors
# For license information, please see license.txt

import frappe
from frappe.tests import IntegrationTestCase

from dogrudan_erpnext.dogrudan_erpnext.doctype.dogrudan_settings.dogrudan_settings import SINGLE, service_url


class TestDogrudanSettings(IntegrationTestCase):
    def test_address_defaults_are_full_https_addresses(self):
        for df in frappe.get_meta(SINGLE).fields:
            if df.options == "URL" and df.default:
                with self.subTest(field=df.fieldname):
                    self.assertTrue(df.default.startswith("https://") and not df.default.endswith("/"))

    def test_never_saved_settings_give_the_default_addresses(self):
        frappe.db.delete("Singles", {"doctype": SINGLE})
        frappe.clear_document_cache(SINGLE, SINGLE)
        self.assertEqual(service_url("Test", "merkez"), frappe.get_meta(SINGLE).get_field("test_merkez_url").default)

    def test_the_code_reads_only_the_field(self):
        settings = frappe.get_single(SINGLE)
        settings.test_merkez_url = "https://merkez.example.com/"
        settings.production_earsiv_url = None
        settings.save()
        self.assertEqual(service_url("Test", "merkez"), "https://merkez.example.com")
        with self.assertRaises(frappe.ValidationError):
            service_url("Canlı", "earsiv")

    def test_plain_http_refused(self):
        settings = frappe.get_single(SINGLE)
        settings.test_earsiv_url = "http://earsiv.example.com"
        with self.assertRaises(frappe.ValidationError):
            settings.save()
