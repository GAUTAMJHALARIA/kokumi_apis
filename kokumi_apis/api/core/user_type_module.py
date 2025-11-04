import frappe


@frappe.whitelist()
def user_type_module_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "User Type Module",
        fields=["name", "module"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("User Type Module")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_user_type_modules(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "User Type Module",
        fields=["name", "module"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("User Type Module")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_user_type_module(name):
    try:
        if frappe.db.exists("User Type Module", name):
            doc = frappe.get_doc("User Type Module", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"User Type Module {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "User Type Module Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_user_type_module(**kwargs):
    try:
        doc = frappe.new_doc("User Type Module")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "User Type Module created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "User Type Module Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_user_type_module(name, **kwargs):
    try:
        if frappe.db.exists("User Type Module", name):
            doc = frappe.get_doc("User Type Module", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "User Type Module updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"User Type Module {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "User Type Module Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_user_type_module(name):
    try:
        if frappe.db.exists("User Type Module", name):
            frappe.delete_doc("User Type Module", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "User Type Module deleted successfully"}
        return {"status": "error", "message": f"User Type Module {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "User Type Module Deletion Error")
        return {"status": "error", "message": str(e)}, 500
