import frappe


@frappe.whitelist()
def item_reorder_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item Reorder",
        fields=["name", "warehouse_group", "warehouse", "warehouse_reorder_level", "warehouse_reorder_qty"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Item Reorder")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_item_reorders(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item Reorder",
        fields=["name", "warehouse_group", "warehouse", "warehouse_reorder_level", "warehouse_reorder_qty", "material_request_type"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Item Reorder")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_item_reorder(name):
    try:
        if frappe.db.exists("Item Reorder", name):
            doc = frappe.get_doc("Item Reorder", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Item Reorder {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Reorder Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_item_reorder(**kwargs):
    try:
        doc = frappe.new_doc("Item Reorder")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Item Reorder created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Reorder Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_item_reorder(name, **kwargs):
    try:
        if frappe.db.exists("Item Reorder", name):
            doc = frappe.get_doc("Item Reorder", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Item Reorder updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Item Reorder {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Reorder Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_item_reorder(name):
    try:
        if frappe.db.exists("Item Reorder", name):
            frappe.delete_doc("Item Reorder", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Item Reorder deleted successfully"}
        return {"status": "error", "message": f"Item Reorder {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Reorder Deletion Error")
        return {"status": "error", "message": str(e)}, 500
