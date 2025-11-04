import frappe


@frappe.whitelist()
def workspace_quick_list_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Workspace Quick List",
        fields=["name", "document_type", "label", "quick_list_filter"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Workspace Quick List")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_workspace_quick_lists(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Workspace Quick List",
        fields=["name", "document_type", "label", "quick_list_filter"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Workspace Quick List")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_workspace_quick_list(name):
    try:
        if frappe.db.exists("Workspace Quick List", name):
            doc = frappe.get_doc("Workspace Quick List", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Workspace Quick List {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Quick List Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_workspace_quick_list(**kwargs):
    try:
        doc = frappe.new_doc("Workspace Quick List")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Workspace Quick List created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Quick List Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_workspace_quick_list(name, **kwargs):
    try:
        if frappe.db.exists("Workspace Quick List", name):
            doc = frappe.get_doc("Workspace Quick List", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Workspace Quick List updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Workspace Quick List {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Quick List Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_workspace_quick_list(name):
    try:
        if frappe.db.exists("Workspace Quick List", name):
            frappe.delete_doc("Workspace Quick List", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Workspace Quick List deleted successfully"}
        return {"status": "error", "message": f"Workspace Quick List {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Quick List Deletion Error")
        return {"status": "error", "message": str(e)}, 500
