# Copyright (c) 2026, Framras AS and contributors
# For license information, please see license.txt

"""Doğrudan Ayarları: GİB's service addresses per environment, for every company (a Single). The
fields come with GİB's published addresses as defaults; the code reads only the fields."""

from __future__ import annotations

import frappe
from frappe import _
from frappe.model.document import Document

SINGLE = "Dogrudan Settings"
ENVIRONMENTS = {"Test": "test", "Canlı": "production"}
SERVICES = ("merkez", "earsiv")


class DogrudanSettings(Document):
	def validate(self) -> None:
		for df in self.meta.get("fields", {"options": "URL"}):
			url = (self.get(df.fieldname) or "").strip().rstrip("/")
			self.set(df.fieldname, url or None)
			if url and not url.startswith("https://"):
				frappe.throw(_("{0} https:// ile başlamalı.").format(_(df.label)))


def service_url(environment: str, service: str) -> str:
	"""The address of GİB's ``service`` (merkez, earsiv) for ``environment`` (Test, Canlı), as in its
	field; an empty field is reported."""
	prefix = ENVIRONMENTS.get(environment)
	if not prefix or service not in SERVICES:
		frappe.throw(_("Bilinmeyen GİB ortamı veya servisi: {0} / {1}").format(environment, service))
	fieldname = f"{prefix}_{service}_url"
	value = (frappe.get_cached_doc(SINGLE).get(fieldname) or "").rstrip("/")
	if not value:
		label = frappe.get_meta(SINGLE).get_label(fieldname)
		frappe.throw(_("Doğrudan Ayarları'nda {0} ortamı için adres girilmemiş: {1}").format(environment, label), title=_("Doğrudan"))
	return value
