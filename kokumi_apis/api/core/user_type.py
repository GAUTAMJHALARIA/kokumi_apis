import frappe


@frappe.whitelist()
def user_type_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "User Type",
        fields=["name", "role"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("User Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_user_types(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "User Type",
        fields=["name", "role"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("User Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_user_type(name):
    try:
        if frappe.db.exists("User Type", name):
            doc = frappe.get_doc("User Type", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"User Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "User Type Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_user_type(**kwargs):
    try:
        doc = frappe.new_doc("User Type")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "User Type created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "User Type Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_user_type(name, **kwargs):
    try:
        if frappe.db.exists("User Type", name):
            doc = frappe.get_doc("User Type", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "User Type updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"User Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "User Type Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_user_type(name):
    try:
        if frappe.db.exists("User Type", name):
            frappe.delete_doc("User Type", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "User Type deleted successfully"}
        return {"status": "error", "message": f"User Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "User Type Deletion Error")
        return {"status": "error", "message": str(e)}, 500
