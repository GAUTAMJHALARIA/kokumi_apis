import frappe


@frappe.whitelist()
def bom_website_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Website Item",
        fields=["name", "item_code", "item_name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("BOM Website Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_website_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Website Item",
        fields=["name", "item_code", "item_name", "qty", "parent"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("BOM Website Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_website_item(name):
    try:
        if frappe.db.exists("BOM Website Item", name):
            doc = frappe.get_doc("BOM Website Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Website Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Website Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_bom_website_item(**kwargs):
    try:
        doc = frappe.new_doc("BOM Website Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "BOM Website Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Website Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_bom_website_item(name, **kwargs):
    try:
        if frappe.db.exists("BOM Website Item", name):
            doc = frappe.get_doc("BOM Website Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Website Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Website Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Website Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_bom_website_item(name):
    try:
        if frappe.db.exists("BOM Website Item", name):
            frappe.delete_doc("BOM Website Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Website Item deleted successfully"}
        return {"status": "error", "message": f"BOM Website Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Website Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
