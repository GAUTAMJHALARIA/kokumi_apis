import frappe


@frappe.whitelist()
def payment_order_reference_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Payment Order Reference",
        fields=["name", "reference_doctype", "reference_name", "amount"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Payment Order Reference")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_payment_order_references(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Payment Order Reference",
        fields=["name", "reference_doctype", "reference_name", "amount"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Payment Order Reference")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_payment_order_reference(name):
    try:
        if frappe.db.exists("Payment Order Reference", name):
            doc = frappe.get_doc("Payment Order Reference", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Payment Order Reference {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Order Reference Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_payment_order_reference(**kwargs):
    try:
        doc = frappe.new_doc("Payment Order Reference")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Payment Order Reference created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Order Reference Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_payment_order_reference(name, **kwargs):
    try:
        if frappe.db.exists("Payment Order Reference", name):
            doc = frappe.get_doc("Payment Order Reference", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Payment Order Reference updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Payment Order Reference {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Order Reference Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_payment_order_reference(name):
    try:
        if frappe.db.exists("Payment Order Reference", name):
            frappe.delete_doc("Payment Order Reference", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Payment Order Reference deleted successfully"}
        return {"status": "error", "message": f"Payment Order Reference {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Order Reference Deletion Error")
        return {"status": "error", "message": str(e)}, 500
