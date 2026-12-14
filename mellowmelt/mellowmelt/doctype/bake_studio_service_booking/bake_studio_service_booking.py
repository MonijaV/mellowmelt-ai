
# Copyright (c) 2026, Monija and contributors
# For license information, please see license.txt


import frappe
from frappe.model.document import Document
from frappe.utils import (
    cint,
    getdate,
    get_datetime,
    now_datetime,
    time_diff_in_seconds
)


class BakeStudioServiceBooking(Document):

    def validate(self):
        self.validate_guest_count()
        self.validate_room_capacity()
        self.validate_room_availability()

    # 1. GUEST COUNT VALIDATION
    def validate_guest_count(self):
        guests = cint(self.number_of_guests)

        if guests < 1 or guests > 6:
            frappe.throw("Number of guests must be between 1 and 6.")

    # 2. ROOM CAPACITY VALIDATION
    def validate_room_capacity(self):
        guests = cint(self.number_of_guests)

        if self.room_selection in ["Room 1", "Room 2"]:
            if guests > 3:
                frappe.throw(
                    "A single room can accommodate a maximum of 3 guests. "
                    "Please select Both Rooms."
                )

        elif self.room_selection == "Both Rooms":
            if guests > 6:
                frappe.throw(
                    "Both rooms can accommodate a maximum of 6 guests."
                )

    # 3. ROOM AVAILABILITY VALIDATION
    def validate_room_availability(self):
        active_statuses = [
            "Quotation Created",
            "Awaiting Customer Approval",
            "Awaiting Room Payment",
            "Confirmed"
        ]

        if self.booking_status not in active_statuses:
            return

        self.check_room_availability()

    def check_room_availability(self):
        existing_bookings = frappe.get_all(
            "Bake Studio Service Booking",
            filters={
                "booking_date": self.booking_date,
                "session_slot": self.session_slot
            },
            fields=[
                "name",
                "room_selection",
                "booking_status",
                "quotation_submitted_at"
            ]
        )

        for booking in existing_bookings:
            if booking.name == self.name:
                continue

            if booking.booking_status in [
                "Draft", "Cancelled", "Completed"
            ]:
                continue

            if booking.booking_status == "Confirmed":
                is_active = True

            elif booking.booking_status in [
                "Quotation Created",
                "Awaiting Customer Approval",
                "Awaiting Room Payment"
            ]:
                if not booking.quotation_submitted_at:
                    continue

                elapsed_seconds = time_diff_in_seconds(
                    now_datetime(),
                    get_datetime(booking.quotation_submitted_at)
                )

                is_active = elapsed_seconds < 3600

            else:
                is_active = False

            if not is_active:
                continue

            if (
                self.room_selection == "Both Rooms"
                or booking.room_selection == "Both Rooms"
                or self.room_selection == booking.room_selection
            ):
                frappe.throw(
                    f"{booking.room_selection} is already reserved "
                    "for the selected date and session slot."
                )

    # 4. GET ITEM SELLING PRICE
    def get_item_selling_price(self, item_code):
        prices = frappe.get_all(
            "Item Price",
            filters={
                "item_code": item_code,
                "price_list": "Standard Selling",
                "selling": 1
            },
            fields=[
                "price_list_rate",
                "currency",
                "valid_from",
                "valid_upto"
            ],
            order_by="valid_from desc"
        )

        today = getdate()

        for price in prices:
            if price.currency != "INR":
                continue

            if price.valid_from and getdate(price.valid_from) > today:
                continue

            if price.valid_upto and getdate(price.valid_upto) < today:
                continue

            return price.price_list_rate

        frappe.throw(
            f"No valid Standard Selling price found for Item {item_code}."
        )

    # 5. GET INGREDIENT PACKAGE
    def get_ingredient_package(self):
        cake_packages = {
            "FG-CHOC-CAKE-Chocolate Cake – 500g": "BS-ING-500G",
            "FG-CHOC-CAKE-Chocolate Cake – 1kg": "BS-ING-1KG",
            "FG-CHOC-CAKE-Chocolate Cake – 2kg": "BS-ING-2KG"
        }

        ingredient_item = cake_packages.get(self.cake_item)

        if not ingredient_item:
            frappe.throw(
                "Ingredient package is not configured for this cake item."
            )

        return ingredient_item
    @frappe.whitelist()
    def start_session(self):
        if self.booking_status != "Confirmed":
            frappe.throw("Only confirmed bookings can start a session.")
        if self.session_status != "Not Started":
            frappe.throw("This session has already been started or completed.")
        self.db_set("session_status","In Progress")
        return "Bake Studio session started successfully."
    
    @frappe.whitelist()
    def fetch_bom_ingredients(self):
        if not self.cake_item:
            frappe.throw("Please select a Cake Item first.")
        bom_name = frappe.db.get_value(
        "BOM",
        {
            "item": self.cake_item,
            "is_active": 1,
            "is_default": 1,
            "docstatus": 1
        },"name")
        if not bom_name:
            frappe.throw(f"No active default BOM found for {self.cake_item}.")

        bom_items = frappe.get_all("BOM Item",
        filters={"parent": bom_name},
        fields=["item_code", "qty"],
        order_by="idx")
        
        if not bom_items:
            frappe.throw("No ingredients found in the selected BOM.")
        ingredients = []
        for item in bom_items:
            ingredients.append({
            "item_code": item.item_code,
            "bom_qty": item.qty,
            "actual_qty": item.qty})
        return ingredients
    
    
    @frappe.whitelist()
    def create_ingredient_stock_entry(self):
        if self.booking_status != "Confirmed":
            frappe.throw("Only confirmed bookings can consume ingredients.")
        if self.session_status != "In Progress":
            frappe.throw("Start the session before creating Stock Entry.")
        if self.stock_entry:
            frappe.throw("Stock Entry has already been created for this booking.")
        if not self.ingredient_consumption:
            frappe.throw("Please fetch BOM ingredients first.")
            
        stock_entry = frappe.new_doc("Stock Entry")
        stock_entry.stock_entry_type = "Material Issue"
        stock_entry.company = frappe.defaults.get_user_default("Company")
        stock_entry.custom_bake_studio_service_booking = self.name
        
        for row in self.ingredient_consumption:
            if not row.item_code:
                frappe.throw("Please select an ingredient in every row.")
            if row.actual_qty <= 0:
                frappe.throw(f"Actual quantity must be greater than zero for {row.item_code}.")
            stock_entry.append("items", {
            "item_code": row.item_code,
            "qty": row.actual_qty,
            "s_warehouse": "Stores - MM"})

        # Insert as Draft. Do not submit here.
        stock_entry.insert()
        return stock_entry.name

	
    @frappe.whitelist()
    def complete_session(self):
        if self.booking_status != "Confirmed":
            frappe.throw("Only confirmed bookings can be completed.")
        if self.session_status != "In Progress":
            frappe.throw("Only sessions that are in progress can be completed.")
        if not self.stock_entry:
            frappe.throw("Please submit the ingredient Stock Entry before completing the session.")
        stock_entry = frappe.get_doc("Stock Entry",self.stock_entry)
        if stock_entry.docstatus != 1:
            frappe.throw("Please submit the Material Issue Stock Entry before completing the session.")
        self.db_set({
            "booking_status": "Completed",
            "session_status": "Completed"})
        return "Bake Studio session completed successfully."


    # 6. CREATE QUOTATION
    
    @frappe.whitelist()
    def create_quotation(self):

        if self.quotation:
            frappe.throw(
                "A submitted Quotation is already linked to this booking."
            )

        # Prevent creating multiple draft quotations.
        existing_draft = frappe.db.exists(
            "Quotation",
            {
                "custom_bake_studio_service_booking": self.name,
                "docstatus": 0
            }
        )

        if existing_draft:
            frappe.throw(
                f"Draft Quotation {existing_draft} already exists. "
                "Please review that Quotation."
            )

        if not self.customer:
            frappe.throw("Please select a Customer.")

        if not self.booking_date or not self.session_slot:
            frappe.throw(
                "Please select the Booking Date and Session Slot."
            )

        if not self.room_selection or not self.cake_item:
            frappe.throw(
                "Please select the Room and Cake Item."
            )

        if not self.name or self.is_new():
            frappe.throw(
                "Please save the booking before creating a Quotation."
            )

        self.check_room_availability()

        room_quantity = (
            2 if self.room_selection == "Both Rooms" else 1
        )

        ingredient_item = self.get_ingredient_package()

        room_rate = self.get_item_selling_price("BS-ROOM")
        assistance_rate = self.get_item_selling_price("BS-ASSIST")
        ingredient_rate = self.get_item_selling_price(ingredient_item)

        company = frappe.defaults.get_user_default("Company")

        if not company:
            frappe.throw(
                "Please configure a default Company for your user."
            )

        quotation = frappe.new_doc("Quotation")

        quotation.quotation_to = "Customer"
        quotation.party_name = self.customer
        quotation.company = company
        quotation.transaction_date = getdate()
        quotation.currency = "INR"
        quotation.selling_price_list = "Standard Selling"

        # Link the Quotation to the booking.
        # The booking's own Quotation field remains empty until submission.
        quotation.custom_bake_studio_service_booking = self.name

        quotation.append("items", {
            "item_code": "BS-ROOM",
            "qty": room_quantity,
            "rate": room_rate
        })

        quotation.append("items", {
            "item_code": "BS-ASSIST",
            "qty": 1,
            "rate": assistance_rate
        })

        quotation.append("items", {
            "item_code": ingredient_item,
            "qty": 1,
            "rate": ingredient_rate
        })

        # Insert only. Do not submit.
        quotation.insert()

        return quotation.name



def link_submitted_quotation_to_booking(doc, method=None):

    booking_name = doc.custom_bake_studio_service_booking

    if not booking_name:
        return

    booking = frappe.get_doc(
        "Bake Studio Service Booking",
        booking_name
    )

    if booking.quotation and booking.quotation != doc.name:
        frappe.throw(
            "Another Quotation is already linked to this Bake Studio booking."
        )

    # Check availability again before reserving the room.
    booking.check_room_availability()

    # Start the one-hour timer only after Quotation submission.
    booking.db_set({
        "quotation": doc.name,
        "quotation_submitted_at": now_datetime(),
        "booking_status": "Awaiting Customer Approval"
    })

def update_booking_on_sales_order_submit(doc, method=None):

    booking_name = doc.custom_bake_studio_service_booking

    if not booking_name:
        return

    booking = frappe.get_doc(
        "Bake Studio Service Booking",
        booking_name
    )

    if booking.booking_status != "Awaiting Customer Approval":
        frappe.throw(
            "Booking is not awaiting customer approval."
        )

    booking.db_set({
        "sales_order": doc.name,
        "booking_status": "Awaiting Room Payment"
    })


def update_booking_on_payment_submit(doc, method=None):

    if doc.payment_type != "Receive":
        return

    for row in doc.references:

        if row.reference_doctype != "Sales Order":
            continue

        sales_order = frappe.get_doc(
            "Sales Order",
            row.reference_name
        )

        booking_name = sales_order.custom_bake_studio_service_booking

        if not booking_name:
            continue

        booking = frappe.get_doc(
            "Bake Studio Service Booking",
            booking_name
        )

        if booking.booking_status != "Awaiting Room Payment":
            continue

        # Calculate the total room payment required.
        room_names = (
            ["Room 1", "Room 2"]
            if booking.room_selection == "Both Rooms"
            else [booking.room_selection]
        )

        room_charge = 0

        for room_name in room_names:
            charge = frappe.db.get_value(
                "Bake Studio Room",
                {"room_name": room_name},
                "room_charge"
            )

            if charge is None:
                frappe.throw(
                    f"Room charge not configured for {room_name}."
                )

            room_charge += charge

        # Calculate all submitted payments allocated to this Sales Order.
        total_paid = frappe.db.sql("""
            SELECT COALESCE(SUM(per.allocated_amount), 0)
            FROM `tabPayment Entry Reference` per
            INNER JOIN `tabPayment Entry` pe
                ON pe.name = per.parent
            WHERE
                pe.docstatus = 1
                AND pe.payment_type = 'Receive'
                AND pe.party_type = 'Customer'
                AND pe.party = %s
                AND per.reference_doctype = 'Sales Order'
                AND per.reference_name = %s
        """, (booking.customer, sales_order.name))[0][0]

        # Confirm only when the complete room charge is received.
        if total_paid >= room_charge:
            booking.db_set(
                "booking_status",
                "Confirmed"
            )



def cancel_expired_bake_studio_bookings():

    active_statuses = [
        "Awaiting Customer Approval",
        "Awaiting Room Payment"
    ]

    bookings = frappe.get_all(
        "Bake Studio Service Booking",
        filters={
            "booking_status": ["in", active_statuses],
            "quotation_submitted_at": ["is", "set"]
        },
        fields=[
            "name",
            "quotation_submitted_at"
        ]
    )

    current_time = now_datetime()

    for booking in bookings:

        elapsed_seconds = time_diff_in_seconds(
            current_time,
            get_datetime(booking.quotation_submitted_at)
        )

        if elapsed_seconds >= 3600:

            frappe.db.set_value(
                "Bake Studio Service Booking",
                booking.name,
                "booking_status",
                "Cancelled"
            )

		
def link_stock_entry_to_booking(doc, method=None):

    booking_name = doc.custom_bake_studio_service_booking

    if not booking_name:
        return

    if doc.stock_entry_type != "Material Issue":
        return

    booking = frappe.get_doc(
        "Bake Studio Service Booking",
        booking_name
    )

    if booking.booking_status != "Confirmed":
        frappe.throw(
            "Only confirmed Bake Studio bookings can submit ingredient Stock Entries."
        )

    if booking.session_status != "In Progress":
        frappe.throw(
            "The Bake Studio session must be in progress."
        )

    if booking.stock_entry and booking.stock_entry != doc.name:
        frappe.throw(
            "A Stock Entry is already linked to this booking."
        )

    booking.db_set("stock_entry", doc.name)

