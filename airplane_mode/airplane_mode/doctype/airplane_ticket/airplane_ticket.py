# Copyright (c) 2025, bhushan barbuddhe and contributors
# For license information, please see license.txt

import frappe
import random
from frappe.model.document import Document
from frappe.utils import flt

class AirplaneTicket(Document):
	def before_insert(self):
		"""Generate random seat number before document is inserted."""
		if not self.seat:
			random_integer = random.randint(1, 99)
			random_letter = random.choice(['A', 'B', 'C', 'D', 'E'])
			self.seat = f"{random_integer}{random_letter}"
	
	def validate(self):
		self.remove_duplicate_add_ons()
		self.calculate_total_amount()

	def before_submit(self):
		"""Prevent submission if status is not Boarded."""
		if self.status != "Boarded":
			frappe.throw("Airplane Ticket can only be submitted when status is Boarded.")
	
	def remove_duplicate_add_ons(self):
		"""Ensure each add-on item appears only once; keep first occurrence."""
		if not self.add_ons:
			return

		seen_items = set()
		unique_rows = []

		for add_on in self.add_ons:
			item = add_on.item
			if item in seen_items:
				continue

			seen_items.add(item)
			unique_rows.append(add_on)

		if len(unique_rows) != len(self.add_ons):
			self.set("add_ons", unique_rows)

	def calculate_total_amount(self):
		"""Calculate Total Amount = Flight Price + Sum of all add-on amounts"""
		flight_price = flt(self.flight_price)
		add_on_total = sum(
			flt(add_on.amount)
			for add_on in (self.add_ons or [])
		)
		self.total_amount = flight_price + add_on_total
