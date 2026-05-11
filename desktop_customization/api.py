import frappe


def get_user_desktop_profile(user=None):
	if not user:
		user = frappe.session.user

	if user in ("Administrator", "Guest"):
		return None

	profile_name = frappe.db.get_value(
		"Desktop Profile User",
		{"user": user, "parenttype": "Desktop Profile"},
		"parent",
	)

	if profile_name and frappe.db.get_value("Desktop Profile", profile_name, "enabled"):
		return frappe.get_doc("Desktop Profile", profile_name)

	user_roles = set(frappe.get_roles(user))
	profiles = frappe.get_all(
		"Desktop Profile",
		filters={"enabled": 1},
		fields=["name", "priority"],
		order_by="priority desc",
	)

	for p in profiles:
		profile_roles = set(
			frappe.get_all(
				"Has Role",
				filters={"parent": p.name, "parenttype": "Desktop Profile"},
				pluck="role",
			)
		)
		if profile_roles and profile_roles & user_roles:
			return frappe.get_doc("Desktop Profile", p.name)

	return None


def apply_desktop_profile(bootinfo):
	try:
		settings = frappe.get_single("Desktop Customization Settings")
		if not settings.enabled:
			return

		profile = get_user_desktop_profile()
		if not profile:
			return

		allowed_icons = {d.desktop_icon for d in profile.desktop_icons}
		allowed_workspaces = {d.workspace for d in profile.workspaces}
		allowed_sidebars = {d.workspace_sidebar for d in profile.sidebars}

		if allowed_icons:
			bootinfo.desktop_icons = [
				icon for icon in (bootinfo.desktop_icons or [])
				if icon.get("name") in allowed_icons
			]

		if profile.skip_desktop and profile.default_workspace:
			allowed_workspaces.add(profile.default_workspace)

		if allowed_workspaces:
			pages = bootinfo.workspaces.get("pages", []) if bootinfo.workspaces else []
			bootinfo.workspaces["pages"] = [
				page for page in pages if page.get("name") in allowed_workspaces
			]

		desktop_profile_info = {}

		if allowed_sidebars:
			desktop_profile_info["allowed_sidebars"] = list(allowed_sidebars)

		if profile.skip_desktop and profile.default_workspace:
			desktop_profile_info["skip_desktop"] = True
			desktop_profile_info["default_workspace"] = profile.default_workspace

		if desktop_profile_info:
			bootinfo.desktop_profile = desktop_profile_info

	except Exception:
		frappe.log_error("Desktop Customization: Error applying profile")
