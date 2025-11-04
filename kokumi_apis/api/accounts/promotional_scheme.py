import frappe


@frappe.whitelist()
def promotional_scheme_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Promotional Scheme",
        fields=["name", "apply_on", "company"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Promotional Scheme")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_promotional_schemes(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Promotional Scheme",
        fields=["name", "apply_on", "company"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Promotional Scheme")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_promotional_scheme(name):
    try:
        if frappe.db.exists("Promotional Scheme", name):
            doc = frappe.get_doc("Promotional Scheme", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Promotional Scheme {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Promotional Scheme Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_promotional_scheme(**kwargs):
    try:
        doc = frappe.new_doc("Promotional Scheme")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Promotional Scheme created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Promotional Scheme Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_promotional_scheme(name, **kwargs):
    try:
        if frappe.db.exists("Promotional Scheme", name):
            doc = frappe.get_doc("Promotional Scheme", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Promotional Scheme updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Promotional Scheme {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Promotional Scheme Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_promotional_scheme(name):
    try:
        if frappe.db.exists("Promotional Scheme", name):
            frappe.delete_doc("Promotional Scheme", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Promotional Scheme deleted successfully"}
        return {"status": "error", "message": f"Promotional Scheme {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Promotional Scheme Deletion Error")
        return {"status": "error", "message": str(e)}, 500
