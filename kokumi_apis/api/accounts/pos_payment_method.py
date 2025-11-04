import frappe


@frappe.whitelist()
def pos_payment_method_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "POS Payment Method",
        fields=["name", "default", "mode_of_payment", "allow_in_returns"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("POS Payment Method")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pos_payment_methods(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "POS Payment Method",
        fields=["name", "default", "mode_of_payment", "allow_in_returns"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("POS Payment Method")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pos_payment_method(name):
    try:
        if frappe.db.exists("POS Payment Method", name):
            doc = frappe.get_doc("POS Payment Method", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"POS Payment Method {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Payment Method Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_pos_payment_method(**kwargs):
    try:
        doc = frappe.new_doc("POS Payment Method")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "POS Payment Method created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Payment Method Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_pos_payment_method(name, **kwargs):
    try:
        if frappe.db.exists("POS Payment Method", name):
            doc = frappe.get_doc("POS Payment Method", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "POS Payment Method updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"POS Payment Method {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Payment Method Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_pos_payment_method(name):
    try:
        if frappe.db.exists("POS Payment Method", name):
            frappe.delete_doc("POS Payment Method", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "POS Payment Method deleted successfully"}
        return {"status": "error", "message": f"POS Payment Method {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Payment Method Deletion Error")
        return {"status": "error", "message": str(e)}, 500
