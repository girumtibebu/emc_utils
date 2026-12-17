frappe.ui.form.on("EMC Settings", {
	refresh(frm) {
		const $wrap = frm.fields_dict.signatures_html && frm.fields_dict.signatures_html.$wrapper;
		if (!$wrap) return;
		frappe.db
			.get_list("Signature", { fields: ["name", "position", "attach"], order_by: "modified desc", limit: 500 })
			.then((rows) => {
				const esc = frappe.utils.escape_html;
				const items = rows.map((r) => {
					const img = r.attach
						? `<img src="${esc(r.attach)}" style="height:40px;max-width:120px;object-fit:contain;">`
						: `<div style="height:40px;width:120px;"></div>`;
					const pos = r.position ? `<div class="text-muted small">${esc(r.position)}</div>` : "";
					return `<a href="/app/signature/${encodeURIComponent(r.name)}" class="d-flex align-items-center justify-content-between p-3 mb-2 border rounded text-decoration-none" style="color:inherit;">
						<div class="d-flex align-items-center" style="gap:14px;">${img}<div><div>${esc(r.name)}</div>${pos}</div></div>
						<span class="text-muted small">Open</span></a>`;
				});
				$wrap.html(`
					<div class="d-flex justify-content-between align-items-center mb-3">
						<span class="text-muted">${rows.length} signature${rows.length === 1 ? "" : "s"}</span>
						<a class="btn btn-primary btn-sm" href="/app/signature/new">New signature</a>
					</div>
					${items.join("") || '<div class="text-muted">No signatures yet.</div>'}
				`);
			});
	},
});
