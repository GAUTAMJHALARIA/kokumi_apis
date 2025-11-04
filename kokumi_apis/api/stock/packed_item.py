import frappe


@frappe.whitelist()
def packed_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Packed Item",
        fields=["name", "parent_item", "item_code", "description", "qty"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Packed Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_packed_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Packed Item",
        fields=["name", "parent_item", "item_code", "description", "qty", "rate"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Packed Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_packed_item(name):
    try:
        if frappe.db.exists("Packed Item", name):
            doc = frappe.get_doc("Packed Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Packed Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Packed Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_packed_item(**kwargs):
    try:
        doc = frappe.new_doc("Packed Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Packed Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Packed Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_packed_item(name, **kwargs):
    try:
        if frappe.db.exists("Packed Item", name):
            doc = frappe.get_doc("Packed Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Packed Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Packed Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Packed Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_packed_item(name):
    try:
        if frappe.db.exists("Packed Item", name):
            frappe.delete_doc("Packed Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Packed Item deleted successfully"}
        return {"status": "error", "message": f"Packed Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Packed Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
