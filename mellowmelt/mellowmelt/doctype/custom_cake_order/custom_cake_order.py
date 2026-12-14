# Copyright (c) 2026, Monija and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import getdate,today,flt


class CustomCakeOrder(Document):

	def get_customization_surcharge(self,customization_type,option):
		pricing = frappe.get_single("Cake Customization Pricing")

		if getdate(pricing.effective_from) > getdate(today()):
			frappe.throw("The Cake Customization Pricing is not yet effective")

		rates = [
			row for row in pricing.rates
			if row.customization_type == customization_type and row.option == option and row.enabled] 
		if len(rates)!=1:
			frappe.throw(f"Invalid or Disabled Pricing for {customization_type}:{option}")
		return flt(rates[0].surcharge_amount)
	def calculate_custom_cake_price(self, base_price):
		filling = 0
		message = 0
		if self.cake_filling:
			filling = self.get_customization_surcharge("Filling", self.cake_filling)
			decoration_charge = self.get_customization_surcharge("Decoration", self.decoration_type)
		if self.cake_message:
			message = self.get_customization_surcharge("Message", "Personalized Message")
		return {
        "base_price": base_price,
        "filling_charge": filling,
        "decoration_charge": decoration_charge,
        "message_charge": message,
        "total_price": (base_price + filling + decoration_charge + message)}


	def validate_custom_cake_order(self):
		if not self.quantity or self.quantity <= 0:
			frappe.throw("Quantity must be greater than zero!!")
		if getdate(self.required_delivery_date) < getdate(today()):
			frappe.throw("Required Delivery Date cannot be in the past!!")

	@frappe.whitelist()
	def create_quotation(self):
		self.check_permission("write")
		self.validate_custom_cake_order()
		existing_quotation = frappe.db.exists("Quotation",{"custom_custom_cake_order": self.name})
		if self.quotation or existing_quotation:
			frappe.throw("A Quotation already exists for this order.")
		quotation = frappe.new_doc("Quotation")
		quotation.update({
				"quotation_to": "Customer",
				"party_name": self.customer,
				"company": "MellowMelt",
				"transaction_date": today(),
				"order_type": "Sales",
				"selling_price_list": "Standard Selling",
				"currency": "INR",
				"ignore_pricing_rule": 1,
				"custom_cake_order": self.name,
				"custom_required_delivery_date": self.required_delivery_date
			})
		quotation.append("items", {
				"item_code": self.cake_item,
				"qty": self.quantity
			})
		quotation.set_missing_values()
		cake_row = quotation.items[0]
		base_price = flt(cake_row.price_list_rate)
		if base_price <= 0:
			frappe.throw("No valid selling price found for the selected cake")
		prices = self.calculate_custom_cake_price(base_price)
		cake_row.rate = prices["total_price"]
		components = [
				("Base Cake", cake_row.item_name, prices["base_price"]),
				("Filling", self.cake_filling, prices["filling_charge"]),
				("Decoration", self.decoration_type, prices["decoration_charge"]),
				("Personalized Message", self.cake_message, prices["message_charge"])]
	
		for component, description, amount in components:
			total_component_amount = flt(amount) * flt(self.quantity)
			if total_component_amount > 0:
				quotation.append("custom_cake_price_breakdown", {
					"price_component": component,
					"description": description,
					"amount": total_component_amount})
				
		quotation.calculate_taxes_and_totals()
		quotation.insert()
		self.db_set("quotation", quotation.name)
		return quotation.name
	
	
	