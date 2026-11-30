// Live Net Quantity on the form: qty = Quantity x No. of Days x No. of Pages.
// The server applies the same rule before save (emc_utils/item_quantity.py).
(function () {
	const factor = (v) => flt(v) || 1;

	function set_net_qty(frm, cdt, cdn) {
		const row = locals[cdt][cdn];
		if (row.is_section || !flt(row.quantity)) return;
		const qty = flt(row.quantity) * factor(row.number_of_days) * factor(row.number_of_pages);
		if (flt(row.qty) !== qty) frappe.model.set_value(cdt, cdn, "qty", qty);
	}

	const handlers = { quantity: set_net_qty, number_of_days: set_net_qty, number_of_pages: set_net_qty };
	["Quotation Item", "Sales Order Item", "Sales Invoice Item"].forEach((dt) => frappe.ui.form.on(dt, handlers));
})();
