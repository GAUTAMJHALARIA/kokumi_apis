import frappe


@frappe.whitelist()
def oauth_scope_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "OAuth Scope",
        fields=["name", "scope"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("OAuth Scope")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_oauth_scopes(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "OAuth Scope",
        fields=["name", "scope"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("OAuth Scope")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_oauth_scope(name):
    try:
        if frappe.db.exists("OAuth Scope", name):
            doc = frappe.get_doc("OAuth Scope", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"OAuth Scope {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "OAuth Scope Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_oauth_scope(**kwargs):
    try:
        doc = frappe.new_doc("OAuth Scope")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "OAuth Scope created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "OAuth Scope Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_oauth_scope(name, **kwargs):
    try:
        if frappe.db.exists("OAuth Scope", name):
            doc = frappe.get_doc("OAuth Scope", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "OAuth Scope updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"OAuth Scope {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "OAuth Scope Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_oauth_scope(name):
    try:
        if frappe.db.exists("OAuth Scope", name):
            frappe.delete_doc("OAuth Scope", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "OAuth Scope deleted successfully"}
        return {"status": "error", "message": f"OAuth Scope {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "OAuth Scope Deletion Error")
        return {"status": "error", "message": str(e)}, 500
