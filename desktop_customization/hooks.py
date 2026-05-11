app_name = "desktop_customization"
app_title = "Desktop Customization"
app_publisher = "Badeel Technology"
app_description = "This app allows to customize desktop of frappe"
app_email = "developer@badeeltechnology.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "desktop_customization",
# 		"logo": "/assets/desktop_customization/logo.png",
# 		"title": "Desktop Customization",
# 		"route": "/desktop_customization",
# 		"has_permission": "desktop_customization.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/desktop_customization/css/desktop_customization.css"

# NOTE: This app must be loaded AFTER frappe's desk.bundle.js.
# Ensure desktop_customization is last in the Installed Applications
# hooks resolution order.
app_include_js = "/assets/desktop_customization/js/desktop_customization.js"

# Boot Session
# ------------------
boot_session = "desktop_customization.api.apply_desktop_profile"

# include js, css files in header of web template
# web_include_css = "/assets/desktop_customization/css/desktop_customization.css"
# web_include_js = "/assets/desktop_customization/js/desktop_customization.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "desktop_customization/public/scss/website"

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
# app_include_icons = "desktop_customization/public/icons.svg"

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
# 	"methods": "desktop_customization.utils.jinja_methods",
# 	"filters": "desktop_customization.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "desktop_customization.install.before_install"
# after_install = "desktop_customization.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "desktop_customization.uninstall.before_uninstall"
# after_uninstall = "desktop_customization.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "desktop_customization.utils.before_app_install"
# after_app_install = "desktop_customization.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "desktop_customization.utils.before_app_uninstall"
# after_app_uninstall = "desktop_customization.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "desktop_customization.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "desktop_customization.notifications.get_notification_config"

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
# 		"desktop_customization.tasks.all"
# 	],
# 	"daily": [
# 		"desktop_customization.tasks.daily"
# 	],
# 	"hourly": [
# 		"desktop_customization.tasks.hourly"
# 	],
# 	"weekly": [
# 		"desktop_customization.tasks.weekly"
# 	],
# 	"monthly": [
# 		"desktop_customization.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "desktop_customization.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "desktop_customization.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "desktop_customization.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "desktop_customization.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["desktop_customization.utils.before_request"]
# after_request = ["desktop_customization.utils.after_request"]

# Job Events
# ----------
# before_job = ["desktop_customization.utils.before_job"]
# after_job = ["desktop_customization.utils.after_job"]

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
# 	"desktop_customization.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []
