# Copyright (c) 2026, Badeel Technology and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class DesktopProfile(Document):
	def validate(self):
		if self.skip_desktop and not self.default_workspace:
			frappe.throw("Default Workspace is required when Skip Desktop is enabled")
