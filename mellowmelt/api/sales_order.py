import frappe
from frappe.utils import flt

from erpnext.selling.doctype.sales_order.sales_order import (
    make_work_orders as standard_make_work_orders)

@frappe.whitelist(methods=["POST"])
def make_work_orders(items, sales_order, company, project=None):
    so = frappe.get_doc("Sales Order", sales_order)
    cake_order_name = so.get("custom_cake_order")

    if cake_order_name:
        required_advance = flt(so.grand_total) * 0.50
        advance_paid = flt(so.advance_paid)

        if advance_paid < required_advance:
            frappe.throw(
                f"Cannot create Work Order. "
                f"Customer must pay at least 50% advance. "
                f"Required: ₹{required_advance:.2f}, "
                f"Paid: ₹{advance_paid:.2f}"
            )

    return standard_make_work_orders(
        items, sales_order, company, project
    )