import frappe


@frappe.whitelist()
def workspace_custom_block_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Workspace Custom Block",
        fields=["name", "custom_block_name", "label"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Workspace Custom Block")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_workspace_custom_blocks(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Workspace Custom Block",
        fields=["name", "custom_block_name", "label"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Workspace Custom Block")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_workspace_custom_block(name):
    try:
        if frappe.db.exists("Workspace Custom Block", name):
            doc = frappe.get_doc("Workspace Custom Block", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Workspace Custom Block {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Custom Block Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_workspace_custom_block(**kwargs):
    try:
        doc = frappe.new_doc("Workspace Custom Block")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Workspace Custom Block created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Custom Block Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_workspace_custom_block(name, **kwargs):
    try:
        if frappe.db.exists("Workspace Custom Block", name):
            doc = frappe.get_doc("Workspace Custom Block", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Workspace Custom Block updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Workspace Custom Block {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Custom Block Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_workspace_custom_block(name):
    try:
        if frappe.db.exists("Workspace Custom Block", name):
            frappe.delete_doc("Workspace Custom Block", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Workspace Custom Block deleted successfully"}
        return {"status": "error", "message": f"Workspace Custom Block {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Custom Block Deletion Error")
        return {"status": "error", "message": str(e)}, 500
