
frappe.query_reports["Bake Studio Service Report"] = {

    filters: [

        {
            fieldname: "from_date",
            label: __("From Date"),
            fieldtype: "Date"
        },

        {
            fieldname: "to_date",
            label: __("To Date"),
            fieldtype: "Date"
        },

        {
            fieldname: "booking_status",
            label: __("Booking Status"),
            fieldtype: "MultiSelectList",
            get_data: function(txt) {

                const statuses = [
                    "Draft",
                    "Quotation Created",
                    "Awaiting Customer Approval",
                    "Awaiting Room Payment",
                    "Confirmed",
                    "Completed",
                    "Cancelled"
                ];

                return statuses
                    .filter(status =>
                        status.toLowerCase().includes(txt.toLowerCase())
                    )
                    .map(status => ({
                        value: status,
                        description: status
                    }));
            }
        },

        {
            fieldname: "room_selection",
            label: __("Room Selection"),
            fieldtype: "MultiSelectList",
            get_data: function(txt) {

                const rooms = [
                    "Room 1",
                    "Room 2",
                    "Both Rooms"
                ];

                return rooms
                    .filter(room =>
                        room.toLowerCase().includes(txt.toLowerCase())
                    )
                    .map(room => ({
                        value: room,
                        description: room
                    }));
            }
        },

        {
            fieldname: "customer",
            label: __("Customer"),
            fieldtype: "Link",
            options: "Customer"
        }

    ]

};

