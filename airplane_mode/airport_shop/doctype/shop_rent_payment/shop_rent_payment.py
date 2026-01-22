# Copyright (c) 2026, bhushan barbuddhe and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from datetime import datetime


class ShopRentPayment(Document):
	def validate(self):
		"""Auto-fill payment month and year from payment date, and check for duplicates."""
		if self.shop:
			shop_doc = frappe.get_doc("Shop", self.shop)
			if not shop_doc.tenant_name:
				frappe.throw(
					"Cannot create rent payment. Shop must have a tenant assigned.",
					title="No Tenant Assigned"
				)
		
		if self.payment_date:
			payment_date = frappe.utils.getdate(self.payment_date)
			month_names = [
				"January", "February", "March", "April", "May", "June",
				"July", "August", "September", "October", "November", "December"
			]
			self.payment_month = month_names[payment_date.month - 1]
			self.payment_year = payment_date.year
		
		if self.shop and self.payment_month and self.payment_year:
			existing_payment = frappe.db.exists(
				"Shop Rent Payment",
				{
					"shop": self.shop,
					"payment_month": self.payment_month,
					"payment_year": self.payment_year,
					"name": ["!=", self.name],
					"docstatus": ["<", 2] 
				}
			)
			if existing_payment:
				frappe.throw(
					f"Rent payment for {self.payment_month} {self.payment_year} already exists for this shop.",
					title="Duplicate Payment"
				)
	
	def on_submit(self):
		"""Set status to Paid when payment is submitted."""
		self.status = "Paid"


@frappe.whitelist()
def get_payment_schedule(shop_name):
	"""Get payment schedule for a shop based on contract dates."""
	shop = frappe.get_doc("Shop", shop_name)
	
	if not shop.contract_start_date or not shop.contract_expiry_date:
		return []
	
	from frappe.utils import add_months
	
	schedule = []
	current_date = shop.contract_start_date
	end_date = shop.contract_expiry_date
	
	month_names = [
		"January", "February", "March", "April", "May", "June",
		"July", "August", "September", "October", "November", "December"
	]
	
	while current_date <= end_date:
		payment_month = month_names[current_date.month - 1]
		payment_year = current_date.year
		
		existing_payment = frappe.db.exists(
			"Shop Rent Payment",
			{
				"shop": shop_name,
				"payment_month": payment_month,
				"payment_year": payment_year,
				"docstatus": 1
			}
		)
		
		schedule.append({
			"month": payment_month,
			"year": payment_year,
			"due_date": current_date,
			"amount": shop.rent_amount or 0,
			"paid": bool(existing_payment)
		})
		
		current_date = add_months(current_date, 1)
	
	return schedule
