# Copyright (c) 2026, bhushan barbuddhe and contributors
# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator


class AirplaneFlight(WebsiteGenerator):
	def on_submit(self):
		"""Set status to Completed after document is submitted."""
		self.status = "Completed"
	
	def validate(self):
		"""Trigger background job to update gate numbers in tickets when gate number changes."""
		if self.has_value_changed("gate_number") and self.gate_number:
			# Enqueue background job to update gate numbers in tickets
			frappe.enqueue(
				"airplane_mode.airplane_mode.doctype.airplane_flight.airplane_flight.update_ticket_gate_numbers",
				flight_name=self.name,
				gate_number=self.gate_number,
				queue="default",
				timeout=300
			)


@frappe.whitelist()
def update_ticket_gate_numbers(flight_name, gate_number):
	"""Background job to update gate numbers in all tickets for a flight."""
	try:
		# Get all tickets for this flight
		tickets = frappe.get_all(
			"Airplane Ticket",
			filters={"flight": flight_name},
			fields=["name"]
		)
		
		updated_count = 0
		for ticket in tickets:
			frappe.db.set_value("Airplane Ticket", ticket.name, "gate_number", gate_number)
			updated_count += 1
		
		frappe.db.commit()
		frappe.logger().info(f"Updated gate number for {updated_count} ticket(s) for flight {flight_name}")
		
		return {
			"status": "success",
			"updated_count": updated_count
		}
	except Exception as e:
		frappe.logger().error(f"Error updating gate numbers: {str(e)}")
		raise
