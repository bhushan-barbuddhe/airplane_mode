# Copyright (c) 2026, bhushan barbuddhe and contributors
# For license information, please see license.txt

import frappe


def execute():
	"""Create default shop types: Stall, Walk-through, and Normal."""
	default_shop_types = ["Stall", "Walk-through", "Normal"]
	
	created_count = 0
	for shop_type_name in default_shop_types:
		# Check if shop type already exists
		if frappe.db.exists("Shop Type", shop_type_name):
			# Ensure it's enabled
			frappe.db.set_value("Shop Type", shop_type_name, "enabled", 1)
		else:
			try:
				shop_type_doc = frappe.get_doc({
					"doctype": "Shop Type",
					"name": shop_type_name,
					"enabled": 1
				})
				shop_type_doc.insert(ignore_permissions=True)
				created_count += 1
			except Exception as e:
				frappe.log_error(
					title="Error creating Shop Type",
					message=f"Error creating shop type '{shop_type_name}': {str(e)}"
				)
	
	frappe.db.commit()
	
	if created_count > 0:
		frappe.msgprint(f"Successfully created {created_count} default shop type(s).")
