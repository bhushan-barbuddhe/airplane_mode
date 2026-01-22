# Copyright (c) 2026, bhushan barbuddhe and contributors
# For license information, please see license.txt

import frappe
from frappe.utils import getdate, add_months, formatdate
from datetime import datetime


def monthly():
	"""Send rent due reminders to tenants every month."""
	shop_config = frappe.get_single("Shop Configuration")
	
	if not shop_config.rent_due_reminder:
		return
	
	today = getdate()
	current_month = today.strftime("%B")
	current_year = today.year
	
	occupied_shops = frappe.get_all(
		"Shop",
		filters={"status": "Occupied"},
		fields=["name", "shop_name", "shop_number", "tenant_name", "tenant_email", "rent_amount", "airport"]
	)
	
	for shop in occupied_shops:
		existing_payment = frappe.db.exists(
			"Shop Rent Payment",
			{
				"shop": shop["name"],
				"payment_month": current_month,
				"payment_year": current_year,
				"docstatus": 1 
			}
		)
		
		if existing_payment:
			continue
		
		if shop.get("tenant_email"):
			try:
				send_rent_reminder_email(shop, current_month, current_year)
			except Exception as e:
				frappe.log_error(
					title="Rent Reminder Email Error",
					message=f"Error sending rent reminder for shop {shop.get('name')}: {str(e)}"
				)


def send_rent_reminder_email(shop, month, year):
	"""Send rent due reminder email to tenant."""
	airport_doc = frappe.get_doc("Airport", shop["airport"])
	
	rent_amount = shop.get('rent_amount') or 0
	formatted_amount = frappe.format_value(rent_amount, {"fieldtype": "Currency"})
	
	subject = f"Rent Due Reminder - {shop.get('shop_name')} ({month} {year})"
	
	message = f"""
	Dear {shop.get('tenant_name')},
	
	This is a reminder that your rent payment for {shop.get('shop_name')} (Shop Number: {shop.get('shop_number')}) is due for {month} {year}.
	
	Payment Details:
	- Shop: {shop.get('shop_name')} ({shop.get('shop_number')})
	- Airport: {airport_doc.name} ({airport_doc.code})
	- Amount Due: {formatted_amount}
	- Payment Period: {month} {year}
	
	Please make the payment at your earliest convenience.
	
	Thank you for your prompt attention to this matter.
	
	Best regards,
	Airport Management
	"""
	
	frappe.sendmail(
		recipients=[shop.get("tenant_email")],
		subject=subject,
		message=message,
		now=True
	)
