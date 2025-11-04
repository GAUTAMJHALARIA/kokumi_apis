import frappe


@frappe.whitelist()
def email_domain_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Email Domain",
        fields=["name", "email_server", "smtp_server"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Email Domain")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_email_domains(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Email Domain",
        fields=["name", "email_server", "smtp_server"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Email Domain")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_email_domain(name):
    try:
        if frappe.db.exists("Email Domain", name):
            doc = frappe.get_doc("Email Domain", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Email Domain {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Email Domain Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_email_domain(**kwargs):
    try:
        doc = frappe.new_doc("Email Domain")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Email Domain created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Email Domain Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_email_domain(name, **kwargs):
    try:
        if frappe.db.exists("Email Domain", name):
            doc = frappe.get_doc("Email Domain", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Email Domain updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Email Domain {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Email Domain Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_email_domain(name):
    try:
        if frappe.db.exists("Email Domain", name):
            frappe.delete_doc("Email Domain", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Email Domain deleted successfully"}
        return {"status": "error", "message": f"Email Domain {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Email Domain Deletion Error")
        return {"status": "error", "message": str(e)}, 500
