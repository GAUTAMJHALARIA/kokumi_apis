import frappe


@frappe.whitelist()
def pos_profile_user_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "POS Profile User",
        fields=["name", "default", "user"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("POS Profile User")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pos_profile_users(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "POS Profile User",
        fields=["name", "default", "user"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("POS Profile User")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pos_profile_user(name):
    try:
        if frappe.db.exists("POS Profile User", name):
            doc = frappe.get_doc("POS Profile User", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"POS Profile User {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Profile User Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_pos_profile_user(**kwargs):
    try:
        doc = frappe.new_doc("POS Profile User")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "POS Profile User created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Profile User Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_pos_profile_user(name, **kwargs):
    try:
        if frappe.db.exists("POS Profile User", name):
            doc = frappe.get_doc("POS Profile User", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "POS Profile User updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"POS Profile User {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Profile User Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_pos_profile_user(name):
    try:
        if frappe.db.exists("POS Profile User", name):
            frappe.delete_doc("POS Profile User", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "POS Profile User deleted successfully"}
        return {"status": "error", "message": f"POS Profile User {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Profile User Deletion Error")
        return {"status": "error", "message": str(e)}, 500
