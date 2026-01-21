# Copyright (c) 2025, bhushan barbuddhe and contributors
# For license information, please see license.txt

from frappe.model.document import Document


class CrewMember(Document):
	def validate(self):
		"""Set full name from first name and last name."""
		self.full_name = " ".join(filter(None, [self.first_name, self.last_name]))
