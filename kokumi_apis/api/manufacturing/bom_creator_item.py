import frappe


@frappe.whitelist()
def bom_creator_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Creator Item",
        fields=["name", "item_code", "fg_item", "source_warehouse", "qty"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("BOM Creator Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_creator_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Creator Item",
        fields=["name", "item_code", "fg_item", "source_warehouse", "qty", "rate", "uom"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("BOM Creator Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_creator_item(name):
    try:
        if frappe.db.exists("BOM Creator Item", name):
            doc = frappe.get_doc("BOM Creator Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Creator Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Creator Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_bom_creator_item(**kwargs):
    try:
        doc = frappe.new_doc("BOM Creator Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "BOM Creator Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Creator Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_bom_creator_item(name, **kwargs):
    try:
        if frappe.db.exists("BOM Creator Item", name):
            doc = frappe.get_doc("BOM Creator Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Creator Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Creator Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Creator Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_bom_creator_item(name):
    try:
        if frappe.db.exists("BOM Creator Item", name):
            frappe.delete_doc("BOM Creator Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Creator Item deleted successfully"}
        return {"status": "error", "message": f"BOM Creator Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Creator Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
