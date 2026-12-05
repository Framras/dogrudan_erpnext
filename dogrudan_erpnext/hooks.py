app_name = "dogrudan_erpnext"
app_title = "Doğrudan Entegrasyon"
app_publisher = "Framras AS"
app_description = "GİB ile Doğrudan Entegrasyon (e-Fatura, e-İrsaliye, e-Arşiv), trebelge üzerine"
app_license = "mit"

required_apps = ["erpnext", "trebelge"]

# trebelge asks before any integrator sends: these documents go directly, never by two routes.
trebelge_sends_directly = ["dogrudan_erpnext.direct.sends_directly"]
# An invoice waits for the e-İrsaliye of its Delivery Notes (trebelge.outgoing.sales_invoice).
trebelge_despatch_records = ["TR GIB Dogrudan Gonderim"]

after_install = "dogrudan_erpnext.install.add_fields"
after_migrate = ["dogrudan_erpnext.install.add_fields"]

doctype_js = {
    "Sales Invoice": "public/js/sales_invoice.js",
    "Delivery Note": "public/js/delivery_note.js",
}

doc_events = {
    # "e-Belge Durumu" on the ERPNext document follows its newest sending record (trebelge.ebelge_status).
    "TR GIB Dogrudan Gonderim": {"on_change": "trebelge.ebelge_status.follow"},
    "TR GIB eBelge Company Settings": {"validate": "dogrudan_erpnext.direct.validate_direct"},
    # A cancelled e-Arşiv invoice goes into the e-Arşiv report.
    "Sales Invoice": {"on_cancel": "dogrudan_erpnext.earsiv_report.note_cancellation"},
}

scheduler_events = {
    "cron": {
        # Status of the zarfs sent to GİB; sending the e-Arşiv reports
        "*/10 * * * *": [
            "dogrudan_erpnext.direct.check_open",
            "dogrudan_erpnext.postbox.resend_responses",
            "dogrudan_erpnext.earsiv_report.send_reports",
        ],
        # The daily e-Arşiv report of the previous days
        "15 0 * * *": ["dogrudan_erpnext.earsiv_report.prepare_reports"],
    }
}
