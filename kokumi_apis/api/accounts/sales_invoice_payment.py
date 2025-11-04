import frappe


@frappe.whitelist()
def sales_invoice_payment_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Sales Invoice Payment",
        fields=["name", "mode_of_payment", "amount"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Sales Invoice Payment")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_sales_invoice_payments(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Sales Invoice Payment",
        fields=["name", "mode_of_payment", "amount"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Sales Invoice Payment")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_sales_invoice_payment(name):
    try:
        if frappe.db.exists("Sales Invoice Payment", name):
            doc = frappe.get_doc("Sales Invoice Payment", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Sales Invoice Payment {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Invoice Payment Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_sales_invoice_payment(**kwargs):
    try:
        doc = frappe.new_doc("Sales Invoice Payment")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Sales Invoice Payment created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Invoice Payment Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_sales_invoice_payment(name, **kwargs):
    try:
        if frappe.db.exists("Sales Invoice Payment", name):
            doc = frappe.get_doc("Sales Invoice Payment", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Sales Invoice Payment updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Sales Invoice Payment {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Invoice Payment Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_sales_invoice_payment(name):
    try:
        if frappe.db.exists("Sales Invoice Payment", name):
            frappe.delete_doc("Sales Invoice Payment", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Sales Invoice Payment deleted successfully"}
        return {"status": "error", "message": f"Sales Invoice Payment {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Invoice Payment Deletion Error")
        return {"status": "error", "message": str(e)}, 500
