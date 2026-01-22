# Copyright (c) 2026, bhushan barbuddhe and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Shop(Document):
	def validate(self):
		"""Update status based on tenant information and set default rent amount."""
		if self.tenant_name:
			self.status = "Occupied"
		else:
			self.status = "Available"
		
		# Set default rent amount from Shop Configuration if not set
		if not self.rent_amount:
			shop_config = frappe.get_single("Shop Configuration")
			if shop_config.default_rent_amount:
				self.rent_amount = shop_config.default_rent_amount