# Copyright (c) 2025, bhushan barbuddhe and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Airport(Document):
	pass


@frappe.whitelist()
def get_shop_statistics(airport):
	"""Get shop statistics for an airport."""
	total_shops = frappe.db.count("Shop", filters={"airport": airport})
	occupied_shops = frappe.db.count("Shop", filters={"airport": airport, "status": "Occupied"})
	available_shops = frappe.db.count("Shop", filters={"airport": airport, "status": "Available"})
	
	return {
		"total_shops": total_shops,
		"occupied_shops": occupied_shops,
		"available_shops": available_shops
	}
