import frappe


@frappe.whitelist()
def bom_scrap_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Scrap Item",
        fields=["name", "item_code", "item_name", "stock_qty", "rate"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("BOM Scrap Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_scrap_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Scrap Item",
        fields=["name", "item_code", "item_name", "stock_qty", "rate"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("BOM Scrap Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_scrap_item(name):
    try:
        if frappe.db.exists("BOM Scrap Item", name):
            doc = frappe.get_doc("BOM Scrap Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Scrap Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Scrap Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_bom_scrap_item(**kwargs):
    try:
        doc = frappe.new_doc("BOM Scrap Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "BOM Scrap Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Scrap Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_bom_scrap_item(name, **kwargs):
    try:
        if frappe.db.exists("BOM Scrap Item", name):
            doc = frappe.get_doc("BOM Scrap Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Scrap Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Scrap Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Scrap Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_bom_scrap_item(name):
    try:
        if frappe.db.exists("BOM Scrap Item", name):
            frappe.delete_doc("BOM Scrap Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Scrap Item deleted successfully"}
        return {"status": "error", "message": f"BOM Scrap Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Scrap Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
