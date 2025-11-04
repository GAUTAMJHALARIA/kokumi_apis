import frappe


@frappe.whitelist()
def subcontracting_receipt_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Subcontracting Receipt Item",
        fields=["name", "item_code", "qty", "rejected_qty", "rate"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Subcontracting Receipt Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_subcontracting_receipt_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Subcontracting Receipt Item",
        fields=["name", "item_code", "qty", "rejected_qty", "rate", "amount", "warehouse"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Subcontracting Receipt Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_subcontracting_receipt_item(name):
    try:
        if frappe.db.exists("Subcontracting Receipt Item", name):
            doc = frappe.get_doc("Subcontracting Receipt Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Subcontracting Receipt Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subcontracting Receipt Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_subcontracting_receipt_item(**kwargs):
    try:
        doc = frappe.new_doc("Subcontracting Receipt Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Subcontracting Receipt Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subcontracting Receipt Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_subcontracting_receipt_item(name, **kwargs):
    try:
        if frappe.db.exists("Subcontracting Receipt Item", name):
            doc = frappe.get_doc("Subcontracting Receipt Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Subcontracting Receipt Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Subcontracting Receipt Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subcontracting Receipt Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_subcontracting_receipt_item(name):
    try:
        if frappe.db.exists("Subcontracting Receipt Item", name):
            frappe.delete_doc("Subcontracting Receipt Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Subcontracting Receipt Item deleted successfully"}
        return {"status": "error", "message": f"Subcontracting Receipt Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subcontracting Receipt Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
