import frappe


@frappe.whitelist()
def role_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Role",
        fields=["name", "desk_access", "is_custom"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Role")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_roles(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Role",
        fields=["name", "desk_access", "is_custom"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Role")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_role(name):
    try:
        if frappe.db.exists("Role", name):
            doc = frappe.get_doc("Role", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Role {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Role Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_role(**kwargs):
    try:
        doc = frappe.new_doc("Role")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Role created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Role Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_role(name, **kwargs):
    try:
        if frappe.db.exists("Role", name):
            doc = frappe.get_doc("Role", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Role updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Role {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Role Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_role(name):
    try:
        if frappe.db.exists("Role", name):
            frappe.delete_doc("Role", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Role deleted successfully"}
        return {"status": "error", "message": f"Role {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Role Deletion Error")
        return {"status": "error", "message": str(e)}, 500
