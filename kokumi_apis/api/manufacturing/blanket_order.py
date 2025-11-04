import frappe


@frappe.whitelist()
def blanket_order_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Blanket Order",
        fields=["name", "blanket_order_type"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Blanket Order")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_blanket_orders(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Blanket Order",
        fields=["name", "blanket_order_type"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Blanket Order")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_blanket_order(name):
    try:
        if frappe.db.exists("Blanket Order", name):
            doc = frappe.get_doc("Blanket Order", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Blanket Order {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Blanket Order Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_blanket_order(**kwargs):
    try:
        doc = frappe.new_doc("Blanket Order")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Blanket Order created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Blanket Order Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_blanket_order(name, **kwargs):
    try:
        if frappe.db.exists("Blanket Order", name):
            doc = frappe.get_doc("Blanket Order", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Blanket Order updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Blanket Order {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Blanket Order Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_blanket_order(name):
    try:
        if frappe.db.exists("Blanket Order", name):
            frappe.delete_doc("Blanket Order", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Blanket Order deleted successfully"}
        return {"status": "error", "message": f"Blanket Order {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Blanket Order Deletion Error")
        return {"status": "error", "message": str(e)}, 500
