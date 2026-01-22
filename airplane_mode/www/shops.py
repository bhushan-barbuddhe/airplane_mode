# Copyright (c) 2026, bhushan barbuddhe and contributors
# For license information, please see license.txt

import frappe


def get_context(context):
	"""Get context for shops list page."""
	context.no_cache = 1
	context.shops = frappe.get_all(
		"Shop",
		filters={"status": "Available"},
		fields=["name", "shop_name", "shop_number", "area", "rent_amount", "airport"],
		order_by="shop_name"
	)
	
	for shop in context.shops:
		shop["airport_doc"] = frappe.get_doc("Airport", shop.airport)
