
import frappe
from frappe.utils import flt


def update_custom_cake_order_status(doc, method=None):

    sales_order_names = {
        row.reference_name
        for row in doc.references
        if row.reference_doctype == "Sales Order"
    }

    for sales_order_name in sales_order_names:

        sales_order = frappe.get_doc(
            "Sales Order",
            sales_order_name
        )
        cake_order_name = sales_order.get(
            "custom_cake_order"
        )
        if not cake_order_name:
            continue
        cake_order_status = frappe.db.get_value(
            "Custom Cake Order",
            cake_order_name,
            "status"
        )
        if cake_order_status in [
            "In Production",
            "Ready for Pickup",
            "Completed",
            "Cancelled"
        ]:
            continue
        required_advance = flt(sales_order.grand_total) * 0.50
        advance_paid = flt(sales_order.advance_paid)

        if advance_paid >= required_advance:
            new_status = "Confirmed"
        else:
            new_status = "Awaiting Advance Payment"

        frappe.db.set_value(
            "Custom Cake Order",
            cake_order_name,
            "status",
            new_status
        )
