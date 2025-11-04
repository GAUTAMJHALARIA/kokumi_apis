import frappe


@frappe.whitelist()
def custom_html_block_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Custom HTML Block",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Custom HTML Block")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_custom_html_blocks(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Custom HTML Block",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Custom HTML Block")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_custom_html_block(name):
    try:
        if frappe.db.exists("Custom HTML Block", name):
            doc = frappe.get_doc("Custom HTML Block", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Custom HTML Block {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Custom HTML Block Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_custom_html_block(**kwargs):
    try:
        doc = frappe.new_doc("Custom HTML Block")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Custom HTML Block created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Custom HTML Block Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_custom_html_block(name, **kwargs):
    try:
        if frappe.db.exists("Custom HTML Block", name):
            doc = frappe.get_doc("Custom HTML Block", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Custom HTML Block updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Custom HTML Block {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Custom HTML Block Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_custom_html_block(name):
    try:
        if frappe.db.exists("Custom HTML Block", name):
            frappe.delete_doc("Custom HTML Block", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Custom HTML Block deleted successfully"}
        return {"status": "error", "message": f"Custom HTML Block {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Custom HTML Block Deletion Error")
        return {"status": "error", "message": str(e)}, 500
