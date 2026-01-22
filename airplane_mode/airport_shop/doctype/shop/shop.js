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
			
			
			frm.add_custom_button(__("Rent Payment History"), function() {
				frappe.set_route("List", "Shop Rent Payment", {
					shop: frm.doc.name
				});
			}, __("View"));
			
			frm.add_custom_button(__("Payment Schedule"), function() {
				frappe.call({
					method: "airplane_mode.airport_shop.doctype.shop_rent_payment.shop_rent_payment.get_payment_schedule",
					args: {
						shop_name: frm.doc.name
					},
					callback: function(r) {
						if (r.message) {
							let schedule = r.message;
							let html = "<table class='table table-bordered' style='width: 100%;'>";
							html += "<thead><tr><th>Month</th><th>Year</th><th>Due Date</th><th>Amount</th><th>Status</th></tr></thead><tbody>";
							
							schedule.forEach(function(item) {
								html += `<tr>
									<td>${item.month}</td>
									<td>${item.year}</td>
									<td>${frappe.datetime.str_to_user(item.due_date)}</td>
									<td>${format_currency(item.amount)}</td>
									<td>${item.paid ? '<span class="indicator green">Paid</span>' : '<span class="indicator red">Pending</span>'}</td>
								</tr>`;
							});
							
							html += "</tbody></table>";
							
							frappe.msgprint({
								title: __("Payment Schedule"),
								message: html,
								indicator: "blue"
							});
						}
					}
				});
			}, __("View"));
		}
	},
});
