app_name = "mellowmelt"
app_title = "Mellowmelt"
app_publisher = "Monija"
app_description = "Bakery and Confectionary business"
app_email = "monija@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "mellowmelt",
# 		"logo": "/assets/mellowmelt/logo.png",
# 		"title": "Mellowmelt",
# 		"route": "/mellowmelt",
# 		"has_permission": "mellowmelt.api.permission.has_app_permission",
# 	}
# ]

# The dock, the rail down the left of the desk, is a document rather than a hook. Author it in
# Manage Dock on a developer-mode site and press Export to App, and it is written to
# `mellowmelt/dock/mellowmelt/mellowmelt.json` for git to carry. An app that ships none has no
# rail: its sidebar gets a switcher in the header instead.
#
# A companion app, one that extends a host app rather than standing on its own, says so with
# `mount_on` on that same record, and its entries are appended to the host's rail. Mounting keeps
# the companion off the apps screen, so it takes precedence over any add_to_apps_screen above.

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/mellowmelt/css/mellowmelt.css"
# app_include_js = "/assets/mellowmelt/js/mellowmelt.js"

# include js, css files in header of web template
# web_include_css = "/assets/mellowmelt/css/mellowmelt.css"
# web_include_js = "/assets/mellowmelt/js/mellowmelt.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "mellowmelt/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_kanban_js = {"doctype" : "public/js/doctype_kanban.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "mellowmelt/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "mellowmelt.utils.jinja_methods",
# 	"filters": "mellowmelt.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "mellowmelt.install.before_install"
# after_install = "mellowmelt.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "mellowmelt.uninstall.before_uninstall"
# after_uninstall = "mellowmelt.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "mellowmelt.utils.before_app_install"
# after_app_install = "mellowmelt.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "mellowmelt.utils.before_app_uninstall"
# after_app_uninstall = "mellowmelt.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "mellowmelt.build.after_build"

# To hook into the build process of other apps
# The list of apps being built is passed as an argument

# after_app_build = "mellowmelt.build.after_app_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "mellowmelt.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["mellowmelt.search.awesomebar_results"]

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"mellowmelt.tasks.all"
# 	],
# 	"daily": [
# 		"mellowmelt.tasks.daily"
# 	],
# 	"hourly": [
# 		"mellowmelt.tasks.hourly"
# 	],
# 	"weekly": [
# 		"mellowmelt.tasks.weekly"
# 	],
# 	"monthly": [
# 		"mellowmelt.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "mellowmelt.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "mellowmelt.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "mellowmelt.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "mellowmelt.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["mellowmelt.utils.before_request"]
# after_request = ["mellowmelt.utils.after_request"]

# Job Events
# ----------
# before_job = ["mellowmelt.utils.before_job"]
# after_job = ["mellowmelt.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"mellowmelt.auth.validate"
# ]

# on_social_login = "mellowmelt.auth.on_social_login"

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []


doc_events = {
    "Quotation": {
        "on_submit": [
            "mellowmelt.quotation_events.update_custom_cake_order_on_submit",
            "mellowmelt.mellowmelt.doctype.bake_studio_service_booking.bake_studio_service_booking.link_submitted_quotation_to_booking"
        ],
        "on_cancel": "mellowmelt.quotation_events.update_custom_cake_order_on_cancel"
    },

    "Sales Order": {
        "on_submit": [
            "mellowmelt.sales_order_events.update_custom_cake_order_on_submit",
            "mellowmelt.mellowmelt.doctype.bake_studio_service_booking.bake_studio_service_booking.update_booking_on_sales_order_submit"
        ],
        "on_cancel": "mellowmelt.sales_order_events.update_custom_cake_order_on_cancel"
    },

    "Work Order": {
        "before_insert": "mellowmelt.events.work_order.set_custom_cake_specifications",
        "on_submit": "mellowmelt.work_order_events.update_cake_order_on_submit"
    },

    "Delivery Note": {
        "on_submit": "mellowmelt.delivery_note_events.update_custom_cake_order_on_submit"
    },

    "Stock Entry": {
        "on_submit": [
            "mellowmelt.stock_entry_events.update_cake_order_on_manufacture",
            "mellowmelt.mellowmelt.doctype.bake_studio_service_booking.bake_studio_service_booking.link_stock_entry_to_booking"
        ]
    },

    "Payment Entry": {
        "on_submit": [
            "mellowmelt.payment_entry_events.update_custom_cake_order_status",
            "mellowmelt.mellowmelt.doctype.bake_studio_service_booking.bake_studio_service_booking.update_booking_on_payment_submit"
        ],
        "on_cancel": "mellowmelt.payment_entry_events.update_custom_cake_order_status"
    },
    "Serial and Batch Bundle": {
        "before_submit": "mellowmelt.expiry_management.validate_batch_expiry"
    }
}


override_whitelisted_methods = {
    "erpnext.selling.doctype.sales_order.sales_order.make_work_orders":
        "mellowmelt.api.sales_order.make_work_orders"
}

scheduler_events = {
    "cron": {
        "* * * * *": [
            "mellowmelt.mellowmelt.doctype.bake_studio_service_booking.bake_studio_service_booking.cancel_expired_bake_studio_bookings"
        ]
    }
}

