# Copyright (c) 2026, bhushan barbuddhe and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def execute(filters: dict | None = None):
	"""Return columns, data, chart, and summary for the report."""
	columns = get_columns()
	data = get_data()
	chart = get_chart(data)
	summary = get_summary(data)

	return columns, data, None, chart, summary


def get_columns() -> list[dict]:
	"""Return columns for the report."""
	return [
		{
			"label": _("Airline"),
			"fieldname": "airline",
			"fieldtype": "Link",
			"options": "Airline",
			"width": 200,
		},
		{
			"label": _("Revenue"),
			"fieldname": "revenue",
			"fieldtype": "Currency",
			"width": 150,
		},
	]


def get_data() -> list[dict]:
	"""Return data for the report - revenue by airline from submitted tickets."""
	
	all_airlines = frappe.get_all("Airline", fields=["name"], order_by="name")
	
	revenue_data = frappe.db.sql("""
		SELECT 
			airline.name AS airline,
			COALESCE(SUM(ticket.total_amount), 0) AS revenue
		FROM `tabAirline` AS airline
		LEFT JOIN `tabAirplane` AS airplane ON airplane.airline = airline.name
		LEFT JOIN `tabAirplane Flight` AS flight ON flight.airplane = airplane.name
		LEFT JOIN `tabAirplane Ticket` AS ticket ON ticket.flight = flight.name 
			AND ticket.docstatus = 1
		GROUP BY airline.name
		ORDER BY revenue DESC, airline.name
	""", as_dict=True)
	
	revenue_dict = {row.airline: row.revenue for row in revenue_data}
	
	result = []
	for airline in all_airlines:
		airline_name = airline.name
		revenue = revenue_dict.get(airline_name, 0)
		result.append({
			"airline": airline_name,
			"revenue": revenue
		})
	
	return result


def get_chart(data: list[dict]) -> dict:
	"""Return chart configuration for donut chart."""
	chart_data = [row for row in data if row.get("revenue", 0) > 0]
	
	return {
		"data": {
			"labels": [row["airline"] for row in chart_data],
			"datasets": [
				{
					"values": [row["revenue"] for row in chart_data]
				}
			]
		},
		"type": "donut",
		"colors": ["#007bff", "#28a745", "#ffc107", "#dc3545", "#17a2b8", "#6f42c1", "#e83e8c", "#fd7e14"]
	}


def get_summary(data: list[dict]) -> list[dict]:
	"""Return summary section with total revenue."""
	total_revenue = sum(row.get("revenue", 0) for row in data)
	
	return [
		{
			"label": _("Total Revenue"),
			"value": frappe.format_value(total_revenue, {"fieldtype": "Currency"}),
			"indicator": "blue"
		}
	]
