import frappe


@frappe.whitelist()
def mode_of_payment_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Mode of Payment",
        fields=["name", "mode_of_payment"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Mode of Payment")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_mode_of_payments(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Mode of Payment",
        fields=["name", "mode_of_payment"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Mode of Payment")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_mode_of_payment(name):
    try:
        if frappe.db.exists("Mode of Payment", name):
            doc = frappe.get_doc("Mode of Payment", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Mode of Payment {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Mode of Payment Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_mode_of_payment(**kwargs):
    try:
        doc = frappe.new_doc("Mode of Payment")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Mode of Payment created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Mode of Payment Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_mode_of_payment(name, **kwargs):
    try:
        if frappe.db.exists("Mode of Payment", name):
            doc = frappe.get_doc("Mode of Payment", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Mode of Payment updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Mode of Payment {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Mode of Payment Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_mode_of_payment(name):
    try:
        if frappe.db.exists("Mode of Payment", name):
            frappe.delete_doc("Mode of Payment", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Mode of Payment deleted successfully"}
        return {"status": "error", "message": f"Mode of Payment {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Mode of Payment Deletion Error")
        return {"status": "error", "message": str(e)}, 500
