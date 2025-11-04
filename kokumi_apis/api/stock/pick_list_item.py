import frappe


@frappe.whitelist()
def pick_list_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Pick List Item",
        fields=["name", "qty", "picked_qty", "warehouse", "stock_qty"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Pick List Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pick_list_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Pick List Item",
        fields=["name", "qty", "picked_qty", "warehouse", "stock_qty", "item_code"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Pick List Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pick_list_item(name):
    try:
        if frappe.db.exists("Pick List Item", name):
            doc = frappe.get_doc("Pick List Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Pick List Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pick List Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_pick_list_item(**kwargs):
    try:
        doc = frappe.new_doc("Pick List Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Pick List Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pick List Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_pick_list_item(name, **kwargs):
    try:
        if frappe.db.exists("Pick List Item", name):
            doc = frappe.get_doc("Pick List Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Pick List Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Pick List Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pick List Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_pick_list_item(name):
    try:
        if frappe.db.exists("Pick List Item", name):
            frappe.delete_doc("Pick List Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Pick List Item deleted successfully"}
        return {"status": "error", "message": f"Pick List Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pick List Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
