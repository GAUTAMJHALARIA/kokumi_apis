import frappe


@frappe.whitelist()
def bom_update_tool_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Update Tool",
        fields=["name", "new_bom", "current_bom"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("BOM Update Tool")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_update_tools(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Update Tool",
        fields=["name", "new_bom", "current_bom", "update_type"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("BOM Update Tool")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_update_tool(name):
    try:
        if frappe.db.exists("BOM Update Tool", name):
            doc = frappe.get_doc("BOM Update Tool", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Update Tool {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Update Tool Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_bom_update_tool(**kwargs):
    try:
        doc = frappe.new_doc("BOM Update Tool")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "BOM Update Tool created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Update Tool Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_bom_update_tool(name, **kwargs):
    try:
        if frappe.db.exists("BOM Update Tool", name):
            doc = frappe.get_doc("BOM Update Tool", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Update Tool updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Update Tool {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Update Tool Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_bom_update_tool(name):
    try:
        if frappe.db.exists("BOM Update Tool", name):
            frappe.delete_doc("BOM Update Tool", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Update Tool deleted successfully"}
        return {"status": "error", "message": f"BOM Update Tool {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Update Tool Deletion Error")
        return {"status": "error", "message": str(e)}, 500
