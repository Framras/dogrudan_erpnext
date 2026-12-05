// Copyright (c) 2026, Framras AS-Izmir and Contributors
// See license.txt

frappe.ui.form.on("Delivery Note", {
	refresh(frm) {
		if (frm.doc.docstatus !== 1 || frm.doc.is_return) {
			return;
		}
		// Closed to e-document sending (trebelge.closed): the server refuses it, so no button.
		if (frm.doc.ebelge_closed) {
			return;
		}
		frappe.db
			.get_value("TR GIB eBelge Company Settings", { company: frm.doc.company }, "direct_eirsaliye")
			.then(({ message }) => {
				if (!(message?.direct_eirsaliye)) {
					return;
				}
				frm.add_custom_button(
					__("GİB'e Doğrudan Gönder"),
					() =>
						frappe.xcall("dogrudan_erpnext.direct.send_delivery_note", { delivery_note: frm.doc.name }).then((record) => {
							frappe.show_alert({ message: __("Kuyruğa alındı: {0}", [record]), indicator: "green" });
							frm.reload_doc();
						}),
					__("e-İrsaliye")
				);
			});
	},
});
