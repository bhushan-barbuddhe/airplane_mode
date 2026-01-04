# Copyright (c) 2025, bhushan barbuddhe and contributors
# For license information, please see license.txt

import frappe
import random


def execute():
	"""Populate seat field for all existing Airplane Ticket documents."""
	# Get all Airplane Ticket documents where seat is empty or None
	# Using SQL to handle both NULL and empty string cases
	ticket_names = frappe.db.sql(
		"""
		SELECT name
		FROM `tabAirplane Ticket`
		WHERE seat IS NULL OR seat = ''
		""",
		as_dict=True,
	)
	
	if not ticket_names:
		frappe.msgprint("No tickets found without seat assignments.")
		return
	
	# Generate and assign random seat numbers
	updated_count = 0
	for ticket in ticket_names:
		random_integer = random.randint(1, 99)
		random_letter = random.choice(["A", "B", "C", "D", "E"])
		seat_number = f"{random_integer}{random_letter}"
		
		frappe.db.set_value("Airplane Ticket", ticket.name, "seat", seat_number)
		updated_count += 1
	
	# Commit all changes
	frappe.db.commit()
	
	frappe.msgprint(f"Successfully populated seat numbers for {updated_count} ticket(s).")

