import frappe


@frappe.whitelist()
def subcontracting_order_service_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Subcontracting Order Service Item",
        fields=["name", "item_code", "item_name", "qty", "rate"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Subcontracting Order Service Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_subcontracting_order_service_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Subcontracting Order Service Item",
        fields=["name", "item_code", "item_name", "qty", "rate", "amount"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Subcontracting Order Service Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_subcontracting_order_service_item(name):
    try:
        if frappe.db.exists("Subcontracting Order Service Item", name):
            doc = frappe.get_doc("Subcontracting Order Service Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Subcontracting Order Service Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subcontracting Order Service Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_subcontracting_order_service_item(**kwargs):
    try:
        doc = frappe.new_doc("Subcontracting Order Service Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Subcontracting Order Service Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subcontracting Order Service Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_subcontracting_order_service_item(name, **kwargs):
    try:
        if frappe.db.exists("Subcontracting Order Service Item", name):
            doc = frappe.get_doc("Subcontracting Order Service Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Subcontracting Order Service Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Subcontracting Order Service Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subcontracting Order Service Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_subcontracting_order_service_item(name):
    try:
        if frappe.db.exists("Subcontracting Order Service Item", name):
            frappe.delete_doc("Subcontracting Order Service Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Subcontracting Order Service Item deleted successfully"}
        return {"status": "error", "message": f"Subcontracting Order Service Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subcontracting Order Service Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
