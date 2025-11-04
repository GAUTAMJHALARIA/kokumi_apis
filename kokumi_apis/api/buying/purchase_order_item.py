import frappe


@frappe.whitelist()
def purchase_order_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Order Item",
        fields=["name", "item_code", "schedule_date", "qty", "uom"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Purchase Order Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_purchase_order_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Order Item",
        fields=["name", "item_code", "schedule_date", "qty", "uom", "rate", "amount", "warehouse"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Purchase Order Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_purchase_order_item(name):
    try:
        if frappe.db.exists("Purchase Order Item", name):
            doc = frappe.get_doc("Purchase Order Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Purchase Order Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Order Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_purchase_order_item(**kwargs):
    try:
        doc = frappe.new_doc("Purchase Order Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Purchase Order Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Order Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_purchase_order_item(name, **kwargs):
    try:
        if frappe.db.exists("Purchase Order Item", name):
            doc = frappe.get_doc("Purchase Order Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Purchase Order Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Purchase Order Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Order Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_purchase_order_item(name):
    try:
        if frappe.db.exists("Purchase Order Item", name):
            frappe.delete_doc("Purchase Order Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Purchase Order Item deleted successfully"}
        return {"status": "error", "message": f"Purchase Order Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Order Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
