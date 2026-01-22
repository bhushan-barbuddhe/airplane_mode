// Copyright (c) 2026, bhushan barbuddhe and contributors
// For license information, please see license.txt

frappe.ui.form.on("Shop", {
	refresh(frm) {
		if (!frm.is_new()) {
			frm.add_custom_button(__("New Rent Payment"), function() {
				frappe.new_doc("Shop Rent Payment", {
					shop: frm.doc.name,
					payment_date: frappe.datetime.get_today(),
					amount: frm.doc.rent_amount || 0
				});
			}, __("Create"));
			
			// Add button to view rent payment history
			frm.add_custom_button(__("Rent Payment History"), function() {
				frappe.set_route("List", "Shop Rent Payment", {
					shop: frm.doc.name
				});
			}, __("View"));
		}
	},
});
