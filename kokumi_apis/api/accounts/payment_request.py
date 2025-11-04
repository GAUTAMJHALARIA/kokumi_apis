import frappe


@frappe.whitelist()
def payment_request_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Payment Request",
        fields=["name", "naming_series"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Payment Request")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_payment_requests(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Payment Request",
        fields=["name", "naming_series"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Payment Request")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_payment_request(name):
    try:
        if frappe.db.exists("Payment Request", name):
            doc = frappe.get_doc("Payment Request", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Payment Request {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Request Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_payment_request(**kwargs):
    try:
        doc = frappe.new_doc("Payment Request")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Payment Request created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Request Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_payment_request(name, **kwargs):
    try:
        if frappe.db.exists("Payment Request", name):
            doc = frappe.get_doc("Payment Request", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Payment Request updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Payment Request {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Request Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_payment_request(name):
    try:
        if frappe.db.exists("Payment Request", name):
            frappe.delete_doc("Payment Request", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Payment Request deleted successfully"}
        return {"status": "error", "message": f"Payment Request {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Request Deletion Error")
        return {"status": "error", "message": str(e)}, 500
