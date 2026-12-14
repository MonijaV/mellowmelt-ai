// Copyright (c) 2026, Monija and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Bake Studio Service Booking", {
// 	refresh(frm) {

// 	},
// });






frappe.ui.form.on("Bake Studio Service Booking", {

    refresh(frm) {

        // 1. Create Quotation button.
        if (
            !frm.is_new() &&
            !frm.doc.quotation &&
            frm.doc.booking_status === "Draft"
        ) {

            frm.add_custom_button("Create Quotation", () => {

                frappe.call({
                    doc: frm.doc,
                    method: "create_quotation",

                    freeze: true,
                    freeze_message: __("Creating Quotation..."),

                    callback: function(r) {

                        if (r.message) {

                            frappe.show_alert({
                                message: __(
                                    "Draft Quotation {0} created successfully.",
                                    [r.message]
                                ),
                                indicator: "green"
                            });

                            frappe.set_route(
                                "Form",
                                "Quotation",
                                r.message
                            );
                        }
                    }
                });

            }, __("Actions"));
        }


        // 2. Start Session button.
        if (
            !frm.is_new() &&
            frm.doc.booking_status === "Confirmed" &&
            frm.doc.session_status === "Not Started"
        ) {

            frm.add_custom_button("Start Session", () => {

                frappe.call({
                    doc: frm.doc,
                    method: "start_session",

                    freeze: true,
                    freeze_message: __("Starting Bake Studio Session..."),

                    callback: function(r) {

                        if (!r.exc) {

                            frappe.show_alert({
                                message: __("Bake Studio Session Started"),
                                indicator: "green"
                            });

                            frm.reload_doc();
                        }
                    }
                });

            }, __("Actions"));
        }


        // 3. Fetch BOM Ingredients button.
        if (
            !frm.is_new() &&
            frm.doc.session_status === "In Progress" &&
            !frm.doc.stock_entry &&
            (!frm.doc.ingredient_consumption ||
                frm.doc.ingredient_consumption.length === 0)
        ) {

            frm.add_custom_button("Fetch BOM Ingredients", () => {

                frappe.call({
                    doc: frm.doc,
                    method: "fetch_bom_ingredients",

                    freeze: true,
                    freeze_message: __("Fetching BOM Ingredients..."),

                    callback: function(r) {

                        if (r.message) {

                            r.message.forEach(item => {

                                let row = frm.add_child(
                                    "ingredient_consumption"
                                );

                                row.item_code = item.item_code;
                                row.bom_qty = item.bom_qty;
                                row.actual_qty = item.actual_qty;

                            });

                            frm.refresh_field("ingredient_consumption");

                            frappe.show_alert({
                                message: __("BOM ingredients fetched successfully."),
                                indicator: "green"
                            });
                        }
                    }
                });

            }, __("Actions"));
        }


        // 4. Create Material Issue Stock Entry button.
        if (
            !frm.is_new() &&
            frm.doc.booking_status === "Confirmed" &&
            frm.doc.session_status === "In Progress" &&
            !frm.doc.stock_entry &&
            frm.doc.ingredient_consumption &&
            frm.doc.ingredient_consumption.length > 0
        ) {

            frm.add_custom_button("Create Stock Entry", () => {

                frappe.call({
                    doc: frm.doc,
                    method: "create_ingredient_stock_entry",

                    freeze: true,
                    freeze_message: __("Creating Material Issue Stock Entry..."),

                    callback: function(r) {

                        if (r.message) {

                            frappe.show_alert({
                                message: __(
                                    "Stock Entry {0} created successfully.",
                                    [r.message]
                                ),
                                indicator: "green"
                            });

                            frappe.set_route(
                                "Form",
                                "Stock Entry",
                                r.message
                            );
                        }
                    }
                });

            }, __("Actions"));
        }


        // 5. Complete Session button.
        if (
            !frm.is_new() &&
            frm.doc.booking_status === "Confirmed" &&
            frm.doc.session_status === "In Progress" &&
            frm.doc.stock_entry
        ) {

            frm.add_custom_button("Complete Session", () => {

                frappe.call({
                    doc: frm.doc,
                    method: "complete_session",

                    freeze: true,
                    freeze_message: __("Completing Bake Studio Session..."),

                    callback: function(r) {

                        if (!r.exc) {

                            frappe.show_alert({
                                message: __("Bake Studio Session Completed Successfully."),
                                indicator: "green"
                            });

                            frm.reload_doc();
                        }
                    }
                });

            }, __("Actions"));
        }

    }

});




