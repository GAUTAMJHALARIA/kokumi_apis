import frappe


@frappe.whitelist()
def bom_explosion_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Explosion Item",
        fields=["name", "item_code", "item_name", "description", "stock_qty"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("BOM Explosion Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_explosion_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Explosion Item",
        fields=["name", "item_code", "item_name", "description", "stock_qty", "rate", "qty_consumed_per_unit", "amount"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("BOM Explosion Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_explosion_item(name):
    try:
        if frappe.db.exists("BOM Explosion Item", name):
            doc = frappe.get_doc("BOM Explosion Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Explosion Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Explosion Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_bom_explosion_item(**kwargs):
    try:
        doc = frappe.new_doc("BOM Explosion Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "BOM Explosion Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Explosion Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_bom_explosion_item(name, **kwargs):
    try:
        if frappe.db.exists("BOM Explosion Item", name):
            doc = frappe.get_doc("BOM Explosion Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Explosion Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Explosion Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Explosion Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_bom_explosion_item(name):
    try:
        if frappe.db.exists("BOM Explosion Item", name):
            frappe.delete_doc("BOM Explosion Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Explosion Item deleted successfully"}
        return {"status": "error", "message": f"BOM Explosion Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Explosion Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
