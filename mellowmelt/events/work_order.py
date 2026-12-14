
from pydoc import doc

import frappe

def set_custom_cake_specifications(doc, method=None):
    if not doc.sales_order:
        return

    sales_order = frappe.get_doc("Sales Order", doc.sales_order)
    cake_order_name = sales_order.get("custom_cake_order")

    if not cake_order_name:
        return

    cake_order = frappe.get_doc("Custom Cake Order", cake_order_name)

    doc.custom_cake_order = cake_order.name
    doc.custom_cake_filling = cake_order.cake_filling
    doc.custom_decoration_type = cake_order.decoration_type
    doc.custom_decoration_requirements = cake_order.decoration_requirements
    doc.custom_special_instructions = cake_order.special_instructions
    doc.custom_cake_message = cake_order.cake_message
    doc.custom_reference = cake_order.reference_image
