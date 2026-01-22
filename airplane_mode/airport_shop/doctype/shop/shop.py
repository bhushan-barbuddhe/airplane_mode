# Copyright (c) 2026, bhushan barbuddhe and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Shop(Document):
	def validate(self):
		"""Update status based on tenant information."""
		if self.tenant_name:
			self.status = "Occupied"
		else:
			self.status = "Available"
