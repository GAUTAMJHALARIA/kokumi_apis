import frappe


@frappe.whitelist()
def has_role_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Has Role",
        fields=["name", "role"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Has Role")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_has_roles(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Has Role",
        fields=["name", "role"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Has Role")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_has_role(name):
    try:
        if frappe.db.exists("Has Role", name):
            doc = frappe.get_doc("Has Role", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Has Role {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Has Role Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_has_role(**kwargs):
    try:
        doc = frappe.new_doc("Has Role")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Has Role created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Has Role Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_has_role(name, **kwargs):
    try:
        if frappe.db.exists("Has Role", name):
            doc = frappe.get_doc("Has Role", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Has Role updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Has Role {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Has Role Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_has_role(name):
    try:
        if frappe.db.exists("Has Role", name):
            frappe.delete_doc("Has Role", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Has Role deleted successfully"}
        return {"status": "error", "message": f"Has Role {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Has Role Deletion Error")
        return {"status": "error", "message": str(e)}, 500
