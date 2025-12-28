app_name = "kokumi_apis"
app_title = "Kokumi APIs"
app_publisher = "krish"
app_description = "api for kokumi frontend"
app_email = "k.vishwakarma@katalystcs.com.au"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "kokumi_apis",
# 		"logo": "/assets/kokumi_apis/logo.png",
# 		"title": "kokumi_api",
# 		"route": "/kokumi_apis",
# 		"has_permission": "kokumi_apis.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/kokumi_apis/css/kokumi_apis.css"
# app_include_js = "/assets/kokumi_apis/js/kokumi_apis.js"

# include js, css files in header of web template
# web_include_css = "/assets/kokumi_apis/css/kokumi_apis.css"
# web_include_js = "/assets/kokumi_apis/js/kokumi_apis.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "kokumi_apis/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "kokumi_apis/public/icons.svg"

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

# Website Route Rules
# -------------------
# Route all /planning/* paths to the planning.html SPA
website_route_rules = [
	{"from_route": "/planning/<path:app_path>", "to_route": "planning"},
]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "kokumi_apis.utils.jinja_methods",
# 	"filters": "kokumi_apis.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "kokumi_apis.install.before_install"
# after_install = "kokumi_apis.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "kokumi_apis.uninstall.before_uninstall"
# after_uninstall = "kokumi_apis.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "kokumi_apis.utils.before_app_install"
# after_app_install = "kokumi_apis.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "kokumi_apis.utils.before_app_uninstall"
# after_app_uninstall = "kokumi_apis.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "kokumi_apis.notifications.get_notification_config"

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

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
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
# 		"kokumi_apis.tasks.all"
# 	],
# 	"daily": [
# 		"kokumi_apis.tasks.daily"
# 	],
# 	"hourly": [
# 		"kokumi_apis.tasks.hourly"
# 	],
# 	"weekly": [
# 		"kokumi_apis.tasks.weekly"
# 	],
# 	"monthly": [
# 		"kokumi_apis.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "kokumi_apis.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "kokumi_apis.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "kokumi_apis.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["kokumi_apis.utils.before_request"]
# after_request = ["kokumi_apis.utils.after_request"]

# Job Events
# ----------
# before_job = ["kokumi_apis.utils.before_job"]
# after_job = ["kokumi_apis.utils.after_job"]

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
# 	"kokumi_apis.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

