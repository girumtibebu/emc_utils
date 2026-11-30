import unittest

import frappe

from emc_utils.item_quantity import net_qty, set_net_qty


def _row(**kw):
	return frappe._dict({"qty": 0, **kw})


class TestItemQuantity(unittest.TestCase):
	def test_net_qty_multiplies_and_treats_blank_factors_as_one(self):
		self.assertEqual(net_qty(_row(quantity=2, number_of_days=2, number_of_pages=3)), 12)
		self.assertEqual(net_qty(_row(quantity=2, number_of_days=0)), 2)
		self.assertIsNone(net_qty(_row(quantity=0, qty=5)))

	def test_quotation_rows_get_net_qty_and_sections_are_skipped(self):
		doc = frappe._dict(doctype="Quotation", items=[_row(quantity=2, number_of_days=2), _row(is_section=1, quantity=1, qty=0)])
		set_net_qty(doc)
		self.assertEqual(doc["items"][0].qty, 4)
		self.assertEqual(doc["items"][1].qty, 0)

	def test_mapped_rows_keep_their_qty(self):
		# a partially billed order row: the invoice keeps the mapped qty
		doc = frappe._dict(doctype="Sales Invoice", items=[_row(quantity=2, number_of_days=2, qty=1, so_detail="x"), _row(quantity=3, qty=1)])
		set_net_qty(doc)
		self.assertEqual(doc["items"][0].qty, 1)
		self.assertEqual(doc["items"][1].qty, 3)

	def test_other_doctypes_untouched(self):
		doc = frappe._dict(doctype="Purchase Order", items=[_row(quantity=2, number_of_days=2, qty=1)])
		set_net_qty(doc)
		self.assertEqual(doc["items"][0].qty, 1)
