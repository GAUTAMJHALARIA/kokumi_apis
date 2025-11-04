import frappe


@frappe.whitelist()
def pos_invoice_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "POS Invoice Item",
        fields=["name", "item_code", "qty", "rate", "amount"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("POS Invoice Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pos_invoice_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "POS Invoice Item",
        fields=["name", "item_code", "qty", "rate", "amount", "warehouse", "serial_no"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("POS Invoice Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pos_invoice_item(name):
    try:
        if frappe.db.exists("POS Invoice Item", name):
            doc = frappe.get_doc("POS Invoice Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"POS Invoice Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Invoice Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_pos_invoice_item(**kwargs):
    try:
        doc = frappe.new_doc("POS Invoice Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "POS Invoice Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Invoice Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_pos_invoice_item(name, **kwargs):
    try:
        if frappe.db.exists("POS Invoice Item", name):
            doc = frappe.get_doc("POS Invoice Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "POS Invoice Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"POS Invoice Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Invoice Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_pos_invoice_item(name):
    try:
        if frappe.db.exists("POS Invoice Item", name):
            frappe.delete_doc("POS Invoice Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "POS Invoice Item deleted successfully"}
        return {"status": "error", "message": f"POS Invoice Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Invoice Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
