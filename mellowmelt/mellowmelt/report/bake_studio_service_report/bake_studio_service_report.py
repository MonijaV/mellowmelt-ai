
# Copyright (c) 2026, Monija and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import flt


def execute(filters=None):

    filters = filters or {}

    columns = get_columns()
    bookings = get_data(filters)

    report_summary = get_report_summary(bookings)
    chart = get_booking_status_chart(bookings)

    return columns, bookings, None, chart, report_summary


def get_columns():

    return [
        {
            "label": _("Booking ID"),
            "fieldname": "booking_id",
            "fieldtype": "Link",
            "options": "Bake Studio Service Booking",
            "width": 160
        },
        {
            "label": _("Customer"),
            "fieldname": "customer",
            "fieldtype": "Link",
            "options": "Customer",
            "width": 150
        },
        {
            "label": _("Booking Date"),
            "fieldname": "booking_date",
            "fieldtype": "Date",
            "width": 110
        },
        {
            "label": _("Guests"),
            "fieldname": "number_of_guests",
            "fieldtype": "Int",
            "width": 80
        },
        {
            "label": _("Room Selection"),
            "fieldname": "room_selection",
            "fieldtype": "Data",
            "width": 120
        },
        {
            "label": _("Session Slot"),
            "fieldname": "session_slot",
            "fieldtype": "Link",
            "options": "Bake Studio Session Slot",
            "width": 140
        },
        {
            "label": _("Cake Item"),
            "fieldname": "cake_item",
            "fieldtype": "Link",
            "options": "Item",
            "width": 180
        },
        {
            "label": _("Quotation Total"),
            "fieldname": "quotation_total",
            "fieldtype": "Currency",
            "width": 130
        },
        {
            "label": _("Booking Status"),
            "fieldname": "booking_status",
            "fieldtype": "Data",
            "width": 160
        },
        {
            "label": _("Session Status"),
            "fieldname": "session_status",
            "fieldtype": "Data",
            "width": 130
        },
        {
            "label": _("Stock Entry"),
            "fieldname": "stock_entry",
            "fieldtype": "Link",
            "options": "Stock Entry",
            "width": 150
        },
        {
            "label": _("Ingredient Consumption"),
            "fieldname": "ingredient_usage",
            "fieldtype": "Data",
            "width": 350
        }
    ]


def get_data(filters):

    conditions = []

    # Date filters
    if filters.get("from_date"):
        conditions.append([
            "booking_date",
            ">=",
            filters.get("from_date")
        ])

    if filters.get("to_date"):
        conditions.append([
            "booking_date",
            "<=",
            filters.get("to_date")
        ])

    # Multiple Booking Status selections
    booking_statuses = filters.get("booking_status")

    if booking_statuses:
        if isinstance(booking_statuses, str):
            booking_statuses = frappe.parse_json(booking_statuses)

        if booking_statuses:
            conditions.append([
                "booking_status",
                "in",
                booking_statuses
            ])

    # Multiple Room Selection options
    room_selections = filters.get("room_selection")

    if room_selections:
        if isinstance(room_selections, str):
            room_selections = frappe.parse_json(room_selections)

        if room_selections:
            conditions.append([
                "room_selection",
                "in",
                room_selections
            ])

    # Customer filter
    if filters.get("customer"):
        conditions.append([
            "customer",
            "=",
            filters.get("customer")
        ])

    bookings = frappe.get_all(
        "Bake Studio Service Booking",
        filters=conditions,
        fields=[
            "name",
            "customer",
            "booking_date",
            "number_of_guests",
            "room_selection",
            "session_slot",
            "cake_item",
            "quotation",
            "booking_status",
            "session_status",
            "stock_entry"
        ],
        order_by="booking_date desc"
    )

    if not bookings:
        return []

    # Fetch ingredient consumption for all selected bookings.
    booking_names = [booking.name for booking in bookings]

    ingredient_rows = frappe.get_all(
        "Bake Studio Ingredient Consumption",
        filters={
            "parent": ["in", booking_names],
            "parenttype": "Bake Studio Service Booking",
            "parentfield": "ingredient_consumption"
        },
        fields=[
            "parent",
            "item_code",
            "bom_qty",
            "actual_qty",
            "idx"
        ],
        order_by="parent, idx"
    )

    # Group ingredient rows by booking.
    ingredients_by_booking = {}

    for row in ingredient_rows:

        ingredients_by_booking.setdefault(
            row.parent, []
        ).append(row)

    data = []

    for booking in bookings:

        quotation_total = 0

        if booking.quotation:
            quotation_total = frappe.db.get_value(
                "Quotation",
                booking.quotation,
                "grand_total"
            ) or 0

        # Build BOM versus actual consumption details.
        ingredient_details = []

        for ingredient in ingredients_by_booking.get(
            booking.name, []
        ):

            difference = (
                flt(ingredient.actual_qty)
                - flt(ingredient.bom_qty)
            )

            ingredient_details.append(
                "{}: BOM {}, Actual {}, Difference {}".format(
                    ingredient.item_code,
                    ingredient.bom_qty,
                    ingredient.actual_qty,
                    round(difference, 3)
                )
            )

        ingredient_usage = (
            "; ".join(ingredient_details)
            if ingredient_details
            else "Not recorded"
        )

        data.append({
            "booking_id": booking.name,
            "customer": booking.customer,
            "booking_date": booking.booking_date,
            "number_of_guests": booking.number_of_guests,
            "room_selection": booking.room_selection,
            "session_slot": booking.session_slot,
            "cake_item": booking.cake_item,
            "quotation_total": quotation_total,
            "booking_status": booking.booking_status,
            "session_status": booking.session_status,
            "stock_entry": booking.stock_entry,
            "ingredient_usage": ingredient_usage
        })

    return data


def get_report_summary(data):

    total_bookings = len(data)

    completed_sessions = sum(
        1 for row in data
        if row.get("session_status") == "Completed"
    )

    confirmed_bookings = sum(
        1 for row in data
        if row.get("booking_status") == "Confirmed"
    )

    cancelled_bookings = sum(
        1 for row in data
        if row.get("booking_status") == "Cancelled"
    )

    total_quotation_value = sum(
        flt(row.get("quotation_total"))
        for row in data
    )

    currency = frappe.db.get_default("currency") or "INR"

    return [
        {
            "label": _("Total Bookings"),
            "value": total_bookings,
            "datatype": "Int",
            "indicator": "Blue"
        },
        {
            "label": _("Completed Sessions"),
            "value": completed_sessions,
            "datatype": "Int",
            "indicator": "Green"
        },
        {
            "label": _("Confirmed Bookings"),
            "value": confirmed_bookings,
            "datatype": "Int",
            "indicator": "Blue"
        },
        {
            "label": _("Cancelled Bookings"),
            "value": cancelled_bookings,
            "datatype": "Int",
            "indicator": "Red"
        },
        {
            "label": _("Total Quotation Value"),
            "value": total_quotation_value,
            "datatype": "Currency",
            "currency": currency,
            "indicator": "Green"
        }
    ]


def get_booking_status_chart(data):

    status_counts = {}

    for row in data:

        status = row.get("booking_status") or "Not Set"

        status_counts[status] = (
            status_counts.get(status, 0) + 1
        )

    status_order = [
        "Draft",
        "Quotation Created",
        "Awaiting Customer Approval",
        "Awaiting Room Payment",
        "Confirmed",
        "Completed",
        "Cancelled"
    ]

    labels = [
        status for status in status_order
        if status in status_counts
    ]

    # Include any unexpected status values.
    labels.extend(
        status for status in status_counts
        if status not in labels
    )

    values = [
        status_counts[status]
        for status in labels
    ]

    return {
        "data": {
            "labels": labels,
            "datasets": [
                {
                    "name": _("Bookings"),
                    "values": values
                }
            ]
        },
        "type": "bar",
        "height": 250,
        "colors": ["#8B5E3C"]
    }

