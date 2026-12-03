# Copyright (c) 2026, Framras AS-Izmir and Contributors
# See license.txt

"""Doğrudan Entegrasyon's fields on trebelge's company settings: only there when this app is installed."""

from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

from trebelge.integrators import SETTINGS_DOCTYPE

MODULE = "Dogrudan ERPNext"


def add_fields() -> None:
    """after_install and after_migrate. Frappe removes the fields with the app (their module)."""
    create_custom_fields({SETTINGS_DOCTYPE: [{**field, "module": MODULE} for field in FIELDS]}, update=True)


FIELDS = [
    {
        "fieldname": "direct_section",
        "fieldtype": "Section Break",
        "label": "Doğrudan Entegrasyon (GİB)",
        "insert_after": "eirsaliye_sender_alias",
        "description": "Seçilen belge türleri Entegratör yerine GİB'e doğrudan gönderilir; diğerleri Entegratörle gitmeye devam eder.",
    },
    {
        "fieldname": "direct_efatura",
        "fieldtype": "Check",
        "label": "e-Fatura Doğrudan Entegrasyonla",
        "default": "0",
        "insert_after": "direct_section",
    },
    {
        "fieldname": "direct_eirsaliye",
        "fieldtype": "Check",
        "label": "e-İrsaliye Doğrudan Entegrasyonla",
        "default": "0",
        "insert_after": "direct_efatura",
        "description": "İrsaliyeden (Delivery Note) düzenlenen e-İrsaliye. Stok Hareketinden düzenlenen e-İrsaliye Entegratörle gider.",
    },
    {
        "fieldname": "direct_earsiv",
        "fieldtype": "Check",
        "label": "e-Arşiv Doğrudan Entegrasyonla",
        "default": "0",
        "insert_after": "direct_eirsaliye",
        "description": "e-Arşiv faturaları şirket kendisi düzenler, imzalar ve alıcıya e-postayla iletir; GİB'e günlük e-Arşiv raporu verilir.",
    },
    {
        "fieldname": "column_break_direct",
        "fieldtype": "Column Break",
        "insert_after": "direct_earsiv",
    },
    {
        "fieldname": "direct_environment",
        "fieldtype": "Select",
        "label": "GİB Ortamı",
        "options": "Test\nCanlı",
        "default": "Test",
        "insert_after": "column_break_direct",
        "depends_on": "eval:doc.direct_efatura || doc.direct_eirsaliye || doc.direct_earsiv",
        "mandatory_depends_on": "eval:doc.direct_efatura || doc.direct_eirsaliye || doc.direct_earsiv",
    },
    {
        "fieldname": "efatura_postbox_alias",
        "fieldtype": "Data",
        "label": "e-Fatura Posta Kutusu Etiketi (PK)",
        "insert_after": "direct_environment",
        "depends_on": "direct_efatura",
        "mandatory_depends_on": "direct_efatura",
        "description": "GİB'in gelen e-Faturaları ve sistem yanıtlarını teslim ettiği posta kutusu (ör. urn:mail:defaultpk@firma.com.tr).",
    },
    {
        "fieldname": "eirsaliye_postbox_alias",
        "fieldtype": "Data",
        "label": "e-İrsaliye Posta Kutusu Etiketi (PK)",
        "insert_after": "efatura_postbox_alias",
        "depends_on": "direct_eirsaliye",
        "mandatory_depends_on": "direct_eirsaliye",
        "description": "GİB'in gelen e-İrsaliyeleri ve sistem yanıtlarını teslim ettiği posta kutusu (ör. urn:mail:irsaliyepk@firma.com.tr).",
    },
    {
        "fieldname": "tsa_section",
        "fieldtype": "Section Break",
        "label": "Zaman Damgası",
        "insert_after": "pkcs11_pin",
        "depends_on": "direct_earsiv",
        "description": "e-Arşiv raporu zaman damgalı imzalanır (RFC 3161). Servisin adresi ve, istiyorsa, kullanıcı adı ile şifresi (HTTP temel kimlik doğrulama).",
    },
    {
        "fieldname": "tsa_url",
        "fieldtype": "Data",
        "label": "Zaman Damgası Servisi",
        "options": "URL",
        "insert_after": "tsa_section",
        "mandatory_depends_on": "direct_earsiv",
    },
    {
        "fieldname": "column_break_tsa",
        "fieldtype": "Column Break",
        "insert_after": "tsa_url",
    },
    {
        "fieldname": "tsa_username",
        "fieldtype": "Data",
        "label": "Kullanıcı Adı",
        "insert_after": "column_break_tsa",
    },
    {
        "fieldname": "tsa_password",
        "fieldtype": "Password",
        "label": "Şifre",
        "insert_after": "tsa_username",
    },
]
