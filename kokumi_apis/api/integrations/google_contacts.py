import frappe


@frappe.whitelist()
def google_contacts_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Google Contacts",
        fields=["name", "email_id"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Google Contacts")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_google_contactses(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Google Contacts",
        fields=["name", "email_id"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Google Contacts")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_google_contacts(name):
    try:
        if frappe.db.exists("Google Contacts", name):
            doc = frappe.get_doc("Google Contacts", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Google Contacts {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Google Contacts Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_google_contacts(**kwargs):
    try:
        doc = frappe.new_doc("Google Contacts")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Google Contacts created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Google Contacts Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_google_contacts(name, **kwargs):
    try:
        if frappe.db.exists("Google Contacts", name):
            doc = frappe.get_doc("Google Contacts", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Google Contacts updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Google Contacts {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Google Contacts Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_google_contacts(name):
    try:
        if frappe.db.exists("Google Contacts", name):
            frappe.delete_doc("Google Contacts", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Google Contacts deleted successfully"}
        return {"status": "error", "message": f"Google Contacts {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Google Contacts Deletion Error")
        return {"status": "error", "message": str(e)}, 500
