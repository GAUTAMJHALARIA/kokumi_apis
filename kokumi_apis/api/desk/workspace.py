import frappe


@frappe.whitelist()
def workspace_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Workspace",
        fields=["name", "module", "public"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Workspace")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_workspaces(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Workspace",
        fields=["name", "module", "public"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Workspace")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_workspace(name):
    try:
        if frappe.db.exists("Workspace", name):
            doc = frappe.get_doc("Workspace", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Workspace {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_workspace(**kwargs):
    try:
        doc = frappe.new_doc("Workspace")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Workspace created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_workspace(name, **kwargs):
    try:
        if frappe.db.exists("Workspace", name):
            doc = frappe.get_doc("Workspace", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Workspace updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Workspace {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_workspace(name):
    try:
        if frappe.db.exists("Workspace", name):
            frappe.delete_doc("Workspace", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Workspace deleted successfully"}
        return {"status": "error", "message": f"Workspace {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Deletion Error")
        return {"status": "error", "message": str(e)}, 500
