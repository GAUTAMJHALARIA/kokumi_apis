import frappe


@frappe.whitelist()
def contact_email_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Contact Email",
        fields=["name", "email_id", "is_primary"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Contact Email")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_contact_emails(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Contact Email",
        fields=["name", "email_id", "is_primary"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Contact Email")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_contact_email(name):
    try:
        if frappe.db.exists("Contact Email", name):
            doc = frappe.get_doc("Contact Email", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Contact Email {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Contact Email Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_contact_email(**kwargs):
    try:
        doc = frappe.new_doc("Contact Email")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Contact Email created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Contact Email Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_contact_email(name, **kwargs):
    try:
        if frappe.db.exists("Contact Email", name):
            doc = frappe.get_doc("Contact Email", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Contact Email updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Contact Email {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Contact Email Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_contact_email(name):
    try:
        if frappe.db.exists("Contact Email", name):
            frappe.delete_doc("Contact Email", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Contact Email deleted successfully"}
        return {"status": "error", "message": f"Contact Email {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Contact Email Deletion Error")
        return {"status": "error", "message": str(e)}, 500
