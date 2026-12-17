import json

import frappe


def execute():
	# Signature is reached from the Signatures tab in EMC Settings, not from the sidebar.
	from frappe.desk.doctype.custom_sidebar import custom_sidebar as cs

	frappe.set_user("Administrator")
	items = cs.get_site_sidebar_layer(module="Launchpad")
	changed = False
	for row in items:
		if row.get("link_to") == "Signature" and not row.get("hidden"):
			row["hidden"] = 1
			changed = True
	if changed:
		cs.save_site_sidebar(module="Launchpad", items=json.dumps(items))
