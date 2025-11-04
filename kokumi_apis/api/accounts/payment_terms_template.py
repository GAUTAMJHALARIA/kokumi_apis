import frappe


@frappe.whitelist()
def payment_terms_template_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Payment Terms Template",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Payment Terms Template")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_payment_terms_templates(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Payment Terms Template",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Payment Terms Template")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_payment_terms_template(name):
    try:
        if frappe.db.exists("Payment Terms Template", name):
            doc = frappe.get_doc("Payment Terms Template", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Payment Terms Template {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Terms Template Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_payment_terms_template(**kwargs):
    try:
        doc = frappe.new_doc("Payment Terms Template")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Payment Terms Template created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Terms Template Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_payment_terms_template(name, **kwargs):
    try:
        if frappe.db.exists("Payment Terms Template", name):
            doc = frappe.get_doc("Payment Terms Template", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Payment Terms Template updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Payment Terms Template {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Terms Template Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_payment_terms_template(name):
    try:
        if frappe.db.exists("Payment Terms Template", name):
            frappe.delete_doc("Payment Terms Template", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Payment Terms Template deleted successfully"}
        return {"status": "error", "message": f"Payment Terms Template {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Terms Template Deletion Error")
        return {"status": "error", "message": str(e)}, 500
