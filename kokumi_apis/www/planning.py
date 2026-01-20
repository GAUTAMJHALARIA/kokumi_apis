import frappe
from frappe import _

no_cache = 1


def get_context(context):
    # Check if user is logged in
    if frappe.session.user == "Guest":
        # Redirect to Frappe's login page with return URL
        frappe.local.flags.redirect_location = "/login?redirect-to=/planning/advance-planning"
        raise frappe.Redirect
    
    # User is logged in, proceed normally
    csrf_token = frappe.sessions.get_csrf_token()
    frappe.db.commit()  # nosemgrep
    context = frappe._dict()
    context.csrf_token = csrf_token
    context.boot = get_boot()
    return context


@frappe.whitelist(methods=["POST"], allow_guest=True)
def get_context_for_dev():
    if not frappe.conf.developer_mode:
        frappe.throw(frappe._("This method is only meant for developer mode"))
    return get_boot()


def get_boot():
    bootinfo = frappe._dict(
        {
            "site_name": frappe.local.site,
        }
    )
    return bootinfo
