import frappe


@frappe.whitelist()
def purchase_invoice_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Invoice Item",
        fields=["name", "item_code", "qty", "rate", "amount"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Purchase Invoice Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_purchase_invoice_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Invoice Item",
        fields=["name", "item_code", "qty", "rate", "amount"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Purchase Invoice Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_purchase_invoice_item(name):
    try:
        if frappe.db.exists("Purchase Invoice Item", name):
            doc = frappe.get_doc("Purchase Invoice Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Purchase Invoice Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Invoice Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_purchase_invoice_item(**kwargs):
    try:
        doc = frappe.new_doc("Purchase Invoice Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Purchase Invoice Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Invoice Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_purchase_invoice_item(name, **kwargs):
    try:
        if frappe.db.exists("Purchase Invoice Item", name):
            doc = frappe.get_doc("Purchase Invoice Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Purchase Invoice Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Purchase Invoice Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Invoice Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_purchase_invoice_item(name):
    try:
        if frappe.db.exists("Purchase Invoice Item", name):
            frappe.delete_doc("Purchase Invoice Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Purchase Invoice Item deleted successfully"}
        return {"status": "error", "message": f"Purchase Invoice Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Invoice Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
