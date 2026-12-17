from emc_utils.constants import SCOPED_DOCTYPES
from emc_utils import __version__

app_name = "emc_utils"
app_title = "Launchpad"
app_publisher = "emc"
app_description = "Company switcher, child table sections, print enhancements, and desk tools"
app_email = "girum@eternal-media.com"
app_license = "mit"

# Apps screen tile: the landing page for every user
add_to_apps_screen = [
    {
        "name": app_name,
        "logo": "/assets/emc_utils/images/launchpad.svg",
        "title": "Launchpad",
        "route": "/app/my-workspace",
        # below ERPNext (1): 0 would fall back to the default, since the apps screen reads it with "or"
        "sequence_id": 0.5,
    }
]

required_apps = ["erpnext"]

app_include_js = [
    f"/assets/emc_utils/js/sections.js?v={__version__}",
    f"/assets/emc_utils/js/company_switcher.js?v={__version__}",
    f"/assets/emc_utils/js/item_quantity.js?v={__version__}",
]

app_include_css = [
    f"/assets/emc_utils/css/sections.css?v={__version__}",
    f"/assets/emc_utils/css/company_switcher.css?v={__version__}",
]

doctype_js = {
    "Quotation": "public/js/quotation.js",
    "Sales Order": "public/js/sales_order.js",
}

boot_session = "emc_utils.sections.boot_session"

# Company scope list query conditions
_condition = "emc_utils.company_switcher.company_switcher.get_permission_query_conditions"
permission_query_conditions = {doctype: _condition for doctype in SCOPED_DOCTYPES}
permission_query_conditions["*"] = _condition

after_install = "emc_utils.setup.after_install"
after_migrate = "emc_utils.setup.after_migrate"

doc_events = {
    "*": {
        "before_validate": "emc_utils.sections.before_validate_sections",
        "before_print": "emc_utils.sections.before_print_sections",
    },
    # Net Quantity = Quantity x days x pages (see emc_utils/item_quantity.py)
    "Quotation": {"before_validate": "emc_utils.item_quantity.set_net_qty"},
    "Sales Order": {"before_validate": "emc_utils.item_quantity.set_net_qty"},
    "Sales Invoice": {"before_validate": "emc_utils.item_quantity.set_net_qty"},
    "CRM Lead": {
        "before_insert": "emc_utils.crm.set_company",
    },
    "CRM Deal": {
        "before_insert": "emc_utils.crm.set_company",
    },
}

# Frappe CRM: quotation company comes from the deal (see emc_utils/crm.py)
override_whitelisted_methods = {
    "crm.fcrm.doctype.erpnext_crm_settings.erpnext_crm_settings.get_quotation_url": "emc_utils.crm.get_quotation_url",
}

jinja = {
    "methods": [
        "emc_utils.sections.is_section_row",
        "emc_utils.sections.is_subtotal_row",
        "emc_utils.print_settings.get_print_context",
        "emc_utils.doctype.emc_settings.emc_settings.get_emc_settings",
    ]
}
