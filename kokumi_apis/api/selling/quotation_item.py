import frappe


@frappe.whitelist()
def quotation_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Quotation Item",
        fields=["name", "item_code", "qty", "rate", "amount"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Quotation Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_quotation_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Quotation Item",
        fields=["name", "item_code", "qty", "rate", "amount"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Quotation Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_quotation_item(name):
    try:
        if frappe.db.exists("Quotation Item", name):
            doc = frappe.get_doc("Quotation Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Quotation Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quotation Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_quotation_item(**kwargs):
    try:
        doc = frappe.new_doc("Quotation Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Quotation Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quotation Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_quotation_item(name, **kwargs):
    try:
        if frappe.db.exists("Quotation Item", name):
            doc = frappe.get_doc("Quotation Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Quotation Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Quotation Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quotation Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_quotation_item(name):
    try:
        if frappe.db.exists("Quotation Item", name):
            frappe.delete_doc("Quotation Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Quotation Item deleted successfully"}
        return {"status": "error", "message": f"Quotation Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quotation Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
