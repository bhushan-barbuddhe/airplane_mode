# Copyright (c) 2026, bhushan barbuddhe and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class AirplaneFlight(Document):
	def on_submit(self):
		"""Set status to Completed after document is submitted."""
		self.status = "Completed"
