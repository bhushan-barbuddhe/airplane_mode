# Copyright (c) 2025, bhushan barbuddhe and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class FlightPassenger(Document):
	def before_save(self):
		self.full_name = " ".join(filter(None, [self.first_name, self.last_name]))
