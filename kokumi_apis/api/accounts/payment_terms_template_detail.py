import frappe


@frappe.whitelist()
def payment_terms_template_detail_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Payment Terms Template Detail",
        fields=["name", "payment_term", "description", "invoice_portion", "due_date_based_on"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Payment Terms Template Detail")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_payment_terms_template_details(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Payment Terms Template Detail",
        fields=["name", "payment_term", "description", "invoice_portion", "due_date_based_on", "credit_days"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Payment Terms Template Detail")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_payment_terms_template_detail(name):
    try:
        if frappe.db.exists("Payment Terms Template Detail", name):
            doc = frappe.get_doc("Payment Terms Template Detail", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Payment Terms Template Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Terms Template Detail Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_payment_terms_template_detail(**kwargs):
    try:
        doc = frappe.new_doc("Payment Terms Template Detail")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Payment Terms Template Detail created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Terms Template Detail Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_payment_terms_template_detail(name, **kwargs):
    try:
        if frappe.db.exists("Payment Terms Template Detail", name):
            doc = frappe.get_doc("Payment Terms Template Detail", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Payment Terms Template Detail updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Payment Terms Template Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Terms Template Detail Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_payment_terms_template_detail(name):
    try:
        if frappe.db.exists("Payment Terms Template Detail", name):
            frappe.delete_doc("Payment Terms Template Detail", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Payment Terms Template Detail deleted successfully"}
        return {"status": "error", "message": f"Payment Terms Template Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Terms Template Detail Deletion Error")
        return {"status": "error", "message": str(e)}, 500
