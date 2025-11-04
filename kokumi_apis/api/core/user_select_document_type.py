import frappe


@frappe.whitelist()
def user_select_document_type_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "User Select Document Type",
        fields=["name", "document_type"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("User Select Document Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_user_select_document_types(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "User Select Document Type",
        fields=["name", "document_type"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("User Select Document Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_user_select_document_type(name):
    try:
        if frappe.db.exists("User Select Document Type", name):
            doc = frappe.get_doc("User Select Document Type", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"User Select Document Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "User Select Document Type Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_user_select_document_type(**kwargs):
    try:
        doc = frappe.new_doc("User Select Document Type")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "User Select Document Type created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "User Select Document Type Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_user_select_document_type(name, **kwargs):
    try:
        if frappe.db.exists("User Select Document Type", name):
            doc = frappe.get_doc("User Select Document Type", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "User Select Document Type updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"User Select Document Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "User Select Document Type Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_user_select_document_type(name):
    try:
        if frappe.db.exists("User Select Document Type", name):
            frappe.delete_doc("User Select Document Type", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "User Select Document Type deleted successfully"}
        return {"status": "error", "message": f"User Select Document Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "User Select Document Type Deletion Error")
        return {"status": "error", "message": str(e)}, 500
