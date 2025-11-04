import frappe


@frappe.whitelist()
def payment_schedule_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Payment Schedule",
        fields=["name", "payment_term", "description", "due_date", "invoice_portion"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Payment Schedule")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_payment_schedules(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Payment Schedule",
        fields=["name", "payment_term", "description", "due_date", "invoice_portion", "payment_amount"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Payment Schedule")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_payment_schedule(name):
    try:
        if frappe.db.exists("Payment Schedule", name):
            doc = frappe.get_doc("Payment Schedule", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Payment Schedule {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Schedule Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_payment_schedule(**kwargs):
    try:
        doc = frappe.new_doc("Payment Schedule")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Payment Schedule created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Schedule Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_payment_schedule(name, **kwargs):
    try:
        if frappe.db.exists("Payment Schedule", name):
            doc = frappe.get_doc("Payment Schedule", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Payment Schedule updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Payment Schedule {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Schedule Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_payment_schedule(name):
    try:
        if frappe.db.exists("Payment Schedule", name):
            frappe.delete_doc("Payment Schedule", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Payment Schedule deleted successfully"}
        return {"status": "error", "message": f"Payment Schedule {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Schedule Deletion Error")
        return {"status": "error", "message": str(e)}, 500
