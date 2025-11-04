import frappe


@frappe.whitelist()
def payment_term_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Payment Term",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Payment Term")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_payment_terms(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Payment Term",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Payment Term")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_payment_term(name):
    try:
        if frappe.db.exists("Payment Term", name):
            doc = frappe.get_doc("Payment Term", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Payment Term {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Term Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_payment_term(**kwargs):
    try:
        doc = frappe.new_doc("Payment Term")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Payment Term created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Term Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_payment_term(name, **kwargs):
    try:
        if frappe.db.exists("Payment Term", name):
            doc = frappe.get_doc("Payment Term", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Payment Term updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Payment Term {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Term Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_payment_term(name):
    try:
        if frappe.db.exists("Payment Term", name):
            frappe.delete_doc("Payment Term", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Payment Term deleted successfully"}
        return {"status": "error", "message": f"Payment Term {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Term Deletion Error")
        return {"status": "error", "message": str(e)}, 500
