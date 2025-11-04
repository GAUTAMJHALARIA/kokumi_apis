import frappe


@frappe.whitelist()
def delivery_note_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Delivery Note Item",
        fields=["name", "item_code", "qty", "uom", "rate"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Delivery Note Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_delivery_note_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Delivery Note Item",
        fields=["name", "item_code", "qty", "uom", "rate", "amount", "warehouse"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Delivery Note Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_delivery_note_item(name):
    try:
        if frappe.db.exists("Delivery Note Item", name):
            doc = frappe.get_doc("Delivery Note Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Delivery Note Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Delivery Note Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_delivery_note_item(**kwargs):
    try:
        doc = frappe.new_doc("Delivery Note Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Delivery Note Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Delivery Note Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_delivery_note_item(name, **kwargs):
    try:
        if frappe.db.exists("Delivery Note Item", name):
            doc = frappe.get_doc("Delivery Note Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Delivery Note Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Delivery Note Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Delivery Note Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_delivery_note_item(name):
    try:
        if frappe.db.exists("Delivery Note Item", name):
            frappe.delete_doc("Delivery Note Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Delivery Note Item deleted successfully"}
        return {"status": "error", "message": f"Delivery Note Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Delivery Note Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
