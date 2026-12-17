import json

import frappe

BLOCK = "My Workspace Cover"


def execute():
	if not frappe.db.exists("Custom Field", "User-cover_image"):
		frappe.get_doc(
			{
				"doctype": "Custom Field",
				"dt": "User",
				"fieldname": "cover_image",
				"fieldtype": "Attach Image",
				"label": "Cover Image",
				"module": "Launchpad",
			}
		).insert(ignore_permissions=True)

	path = frappe.get_app_path("emc_utils", "launchpad", "custom_html_block", "my_workspace_cover", "my_workspace_cover.json")
	with open(path) as f:
		src = json.load(f)
	fields = {k: src[k] for k in ("html", "script", "style")}
	if frappe.db.exists("Custom HTML Block", BLOCK):
		frappe.db.set_value("Custom HTML Block", BLOCK, fields)
	else:
		frappe.get_doc({"doctype": "Custom HTML Block", "name": BLOCK, **fields}).insert(ignore_permissions=True)
