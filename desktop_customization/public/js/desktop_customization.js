// Skip Desktop — redirect before router initializes
(function () {
	if (!frappe.boot || !frappe.boot.desktop_profile) return;

	var profile = frappe.boot.desktop_profile;
	if (!profile.skip_desktop || !profile.default_workspace) return;

	var slug = profile.default_workspace.toLowerCase().replace(/ /g, "-");
	var path = window.location.pathname;

	if (path === "/desk" || path === "/desk/" || path === "/app" || path === "/app/") {
		window.history.replaceState(null, null, "/desk/" + slug);
	}
})();

$(document).on("app_ready", function () {
	var profile = frappe.boot.desktop_profile;
	if (!profile) return;

	// Prevent navigating back to desktop
	if (profile.skip_desktop && profile.default_workspace) {
		var slug = profile.default_workspace.toLowerCase().replace(/ /g, "-");

		frappe.router.on("change", function () {
			var route = frappe.get_route();
			if (route && (route[0] === "desktop" || route[0] === "")) {
				frappe.set_route(slug);
			}
		});
	}

	// Sidebar filtering
	if (profile.allowed_sidebars && profile.allowed_sidebars.length) {
		var allowed = profile.allowed_sidebars.map(function (s) {
			return s.toLowerCase();
		});
		var sidebar_items = frappe.boot.workspace_sidebar_item;
		if (sidebar_items) {
			Object.keys(sidebar_items).forEach(function (key) {
				if (allowed.indexOf(key) === -1) {
					delete sidebar_items[key];
				}
			});
		}
	}
});
