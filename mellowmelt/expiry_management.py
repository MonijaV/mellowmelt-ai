
import frappe
from frappe import _
from frappe.utils import getdate


def validate_batch_expiry(doc, method=None):
    """
    Prevent expired batches from being consumed or sold.

    Supported transactions:
    - Delivery Note
    - Sales Invoice
    - POS Invoice
    - Stock Entry (selected consumption purposes)

    Expiry is checked against the transaction posting date.
    """

    # Only validate outward stock transactions.
    if doc.type_of_transaction != "Outward":
        return

    voucher_type = doc.voucher_type
    voucher_no = doc.voucher_no

    if not voucher_type or not voucher_no:
        return

    # Determine which transactions should be checked.
    if voucher_type == "Stock Entry":

        purpose = frappe.db.get_value(
            "Stock Entry",
            voucher_no,
            "purpose"
        )

        allowed_purposes = [
            "Material Issue",
            "Material Consumption for Manufacture",
            "Manufacture",
            "Repack"
        ]

        if purpose not in allowed_purposes:
            return

    elif voucher_type not in [
        "Delivery Note",
        "Sales Invoice",
        "POS Invoice"
    ]:
        return

    # Get the actual posting date of the parent transaction.
    transaction_date = frappe.db.get_value(
        voucher_type,
        voucher_no,
        "posting_date"
    )

    if not transaction_date:
        frappe.throw(
            _("Could not determine the posting date for {0} {1}.").format(
                voucher_type,
                voucher_no
            )
        )

    # Validate every batch recorded in this bundle.
    for entry in doc.entries:

        if not entry.batch_no:
            continue

        batch_details = frappe.db.get_value(
            "Batch",
            entry.batch_no,
            ["item", "expiry_date"],
            as_dict=True
        )

        if not batch_details:
            frappe.throw(
                _("Batch {0} does not exist.").format(
                    frappe.bold(entry.batch_no)
                )
            )

        # Compare expiry date with transaction posting date.
        if (
            batch_details.expiry_date
            and getdate(transaction_date) > getdate(batch_details.expiry_date)
        ):
            frappe.throw(
                _(
                    "Cannot consume or sell expired batch {0} "
                    "for item {1}.<br>"
                    "Expiry Date: {2}<br>"
                    "Transaction Date: {3}"
                ).format(
                    frappe.bold(entry.batch_no),
                    frappe.bold(batch_details.item),
                    frappe.format(
                        batch_details.expiry_date,
                        {"fieldtype": "Date"}
                    ),
                    frappe.format(
                        transaction_date,
                        {"fieldtype": "Date"}
                    )
                )
            )
