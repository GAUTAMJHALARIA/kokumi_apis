import frappe


@frappe.whitelist()
def workspace_link_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Workspace Link",
        fields=["name", "type", "label", "link_type", "link_to"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Workspace Link")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_workspace_links(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Workspace Link",
        fields=["name", "type", "label", "link_type", "link_to"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Workspace Link")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_workspace_link(name):
    try:
        if frappe.db.exists("Workspace Link", name):
            doc = frappe.get_doc("Workspace Link", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Workspace Link {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Link Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_workspace_link(**kwargs):
    try:
        doc = frappe.new_doc("Workspace Link")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Workspace Link created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Link Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_workspace_link(name, **kwargs):
    try:
        if frappe.db.exists("Workspace Link", name):
            doc = frappe.get_doc("Workspace Link", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Workspace Link updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Workspace Link {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Link Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_workspace_link(name):
    try:
        if frappe.db.exists("Workspace Link", name):
            frappe.delete_doc("Workspace Link", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Workspace Link deleted successfully"}
        return {"status": "error", "message": f"Workspace Link {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Link Deletion Error")
        return {"status": "error", "message": str(e)}, 500
