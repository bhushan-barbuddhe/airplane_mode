// Copyright (c) 2025, bhushan barbuddhe and contributors
// For license information, please see license.txt

frappe.ui.form.on("Airport", {
	refresh(frm) {
		frm.add_custom_button(__("Shop Statistics"), function() {
			frappe.call({
				method: "airplane_mode.airplane_mode.doctype.airport.airport.get_shop_statistics",
				args: {
					airport: frm.doc.name
				},
				callback: function(r) {
					if (r.message) {
						let stats = r.message;
						let msg = `
							<div style="padding: 10px;">
								<h4>Shop Statistics for ${frm.doc.name}</h4>
								<p><strong>Total Shops:</strong> ${stats.total_shops}</p>
								<p><strong>Occupied Shops:</strong> ${stats.occupied_shops}</p>
								<p><strong>Available Shops:</strong> ${stats.available_shops}</p>
							</div>
						`;
						frappe.msgprint({
							title: __("Shop Statistics"),
							message: msg,
							indicator: "blue"
						});
					}
				}
			});
		});
	},
});
