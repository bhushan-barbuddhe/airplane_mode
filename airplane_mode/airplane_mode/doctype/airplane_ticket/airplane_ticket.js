// Copyright (c) 2025, bhushan barbuddhe and contributors
// For license information, please see license.txt

frappe.ui.form.on("Airplane Ticket", {
	refresh(frm) {
		frm.add_custom_button(__("Assign Seat"), function() {
			let d = new frappe.ui.Dialog({
				title: __("Select Seat"),
				fields: [
					{
						label: __("Seat Number"),
						fieldname: "seat",
						fieldtype: "Data",
						default: frm.doc.seat || "",
						reqd: 1
					}
				],
				primary_action_label: __("Assign"),
				primary_action(values) {
					frm.set_value("seat", values.seat);
					d.hide();
					frm.save();
				}
			});
			d.show();
		}, __("Actions"));
	},
});
