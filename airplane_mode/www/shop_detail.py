# Copyright (c) 2026, bhushan barbuddhe and contributors
# For license information, please see license.txt

import frappe


def get_context(context):
	"""Get context for shop detail page."""
	context.no_cache = 1
	shop_name = frappe.form_dict.get("name")
	
	if not shop_name:
		context.shop_doc = None
		context.airport_doc = None
		return
	
	try:
		context.shop_doc = frappe.get_doc("Shop", shop_name)
		context.airport_doc = frappe.get_doc("Airport", context.shop_doc.airport)
	except (frappe.DoesNotExistError, frappe.ValidationError):
		context.shop_doc = None
		context.airport_doc = None
