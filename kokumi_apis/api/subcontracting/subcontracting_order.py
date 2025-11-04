import frappe


@frappe.whitelist()
def subcontracting_order_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Subcontracting Order",
        fields=["name", "transaction_date", "per_received"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Subcontracting Order")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_subcontracting_orders(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Subcontracting Order",
        fields=["name", "transaction_date", "per_received"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Subcontracting Order")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_subcontracting_order(name):
    try:
        if frappe.db.exists("Subcontracting Order", name):
            doc = frappe.get_doc("Subcontracting Order", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Subcontracting Order {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subcontracting Order Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_subcontracting_order(**kwargs):
    try:
        doc = frappe.new_doc("Subcontracting Order")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Subcontracting Order created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subcontracting Order Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_subcontracting_order(name, **kwargs):
    try:
        if frappe.db.exists("Subcontracting Order", name):
            doc = frappe.get_doc("Subcontracting Order", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Subcontracting Order updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Subcontracting Order {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subcontracting Order Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_subcontracting_order(name):
    try:
        if frappe.db.exists("Subcontracting Order", name):
            frappe.delete_doc("Subcontracting Order", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Subcontracting Order deleted successfully"}
        return {"status": "error", "message": f"Subcontracting Order {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subcontracting Order Deletion Error")
        return {"status": "error", "message": str(e)}, 500
