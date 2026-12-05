// Copyright (c) 2026, Framras AS-Izmir and Contributors
// See license.txt

frappe.ui.form.on("Sales Invoice", {
	refresh(frm) {
		if (frm.doc.docstatus !== 1) {
			return;
		}
		// Closed to e-document sending (trebelge.closed; opening invoices always are, their returns
		// not): the server refuses it, so no button.
		if (frm.doc.ebelge_closed || (frm.doc.is_opening === "Yes" && !frm.doc.is_return)) {
			return;
		}
		frappe.db
			.get_value("TR GIB eBelge Company Settings", { company: frm.doc.company }, ["direct_efatura", "direct_earsiv"])
			.then(({ message }) => {
				// The server tells e-Fatura from e-Arşiv and refuses a type that does not go direct.
				if (!(message?.direct_efatura || message?.direct_earsiv)) {
					return;
				}
				frm.add_custom_button(
					__("GİB'e Doğrudan Gönder"),
					() =>
						frappe.xcall("dogrudan_erpnext.direct.send_sales_invoice", { sales_invoice: frm.doc.name }).then((record) => {
							frappe.show_alert({ message: __("Kuyruğa alındı: {0}", [record]), indicator: "green" });
							frm.reload_doc();
						}),
					__("e-Belge")
				);
			});
	},
});
