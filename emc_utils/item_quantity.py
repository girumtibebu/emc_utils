"""Quantity x No. of Days x No. of Pages -> Net Quantity (qty) on selling item rows.

Users enter Quantity (per day, per page). ERPNext bills, delivers and reports on
qty, so qty = quantity * days * pages. This runs on the server before validate,
so imports, the API, CRM-made quotations and mapped documents get it too.
Rows carried over from an earlier document (a quotation row on a sales order,
an order row on an invoice) keep the qty ERPNext mapped, so partial ordering
and billing still work. The form recalculates live in public/js/item_quantity.js.
"""

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields
from frappe.utils import flt

ITEM_TABLES = {
	"Quotation": "Quotation Item",
	"Sales Order": "Sales Order Item",
	"Sales Invoice": "Sales Invoice Item",
}

# A row with one of these set came from an earlier document.
MAPPED_FROM = {
	"Quotation": (),
	"Sales Order": ("prevdoc_docname", "quotation_item"),
	"Sales Invoice": ("so_detail", "dn_detail", "sales_order", "delivery_note"),
}

FIELDS = [
	{"fieldname": "quantity", "label": "Quantity", "fieldtype": "Float", "default": "1", "in_list_view": 1, "insert_after": "quantity_and_rate"},
	{"fieldname": "number_of_days", "label": "Number of Days", "fieldtype": "Float", "default": "1", "in_list_view": 1, "insert_after": "quantity"},
	{"fieldname": "number_of_pages", "label": "Number of Pages", "fieldtype": "Float", "default": "1", "insert_after": "number_of_days"},
]


def setup_custom_fields():
	# update=False: keep the position and options of fields that already exist on a site.
	create_custom_fields({child: [dict(f) for f in FIELDS] for child in ITEM_TABLES.values()}, update=False)


def net_qty(row):
	"""Quantity x days x pages; a blank or zero factor counts as 1. None when Quantity is blank."""
	if not flt(row.get("quantity")):
		return None
	return flt(row.get("quantity")) * (flt(row.get("number_of_days")) or 1) * (flt(row.get("number_of_pages")) or 1)


def set_net_qty(doc, method=None):
	links = MAPPED_FROM.get(doc.doctype)
	if links is None:
		return
	for row in doc.get("items") or []:
		if row.get("is_section") or any(row.get(f) for f in links):
			continue
		qty = net_qty(row)
		if qty is not None and abs(flt(row.qty) - qty) > 1e-9:
			row.qty = qty
