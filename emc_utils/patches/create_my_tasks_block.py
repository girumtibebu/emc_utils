import json

import frappe


def execute():
	# migrate does not create Custom HTML Blocks, so the My Tasks block is created here.
	path = frappe.get_app_path("emc_utils", "launchpad", "custom_html_block", "my_tasks", "my_tasks.json")
	with open(path) as f:
		src = json.load(f)
	fields = {k: src[k] for k in ("html", "script", "style")}
	if frappe.db.exists("Custom HTML Block", src["name"]):
		frappe.db.set_value("Custom HTML Block", src["name"], fields)
	else:
		frappe.get_doc({"doctype": "Custom HTML Block", "name": src["name"], **fields}).insert(ignore_permissions=True)
