import frappe


@frappe.whitelist()
def contact_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Contact",
        fields=["name", "email_id", "status", "phone"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Contact")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_contacts(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Contact",
        fields=["name", "email_id", "status", "phone"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Contact")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_contact(name):
    try:
        if frappe.db.exists("Contact", name):
            doc = frappe.get_doc("Contact", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Contact {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Contact Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_contact(**kwargs):
    try:
        doc = frappe.new_doc("Contact")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Contact created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Contact Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_contact(name, **kwargs):
    try:
        if frappe.db.exists("Contact", name):
            doc = frappe.get_doc("Contact", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Contact updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Contact {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Contact Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_contact(name):
    try:
        if frappe.db.exists("Contact", name):
            frappe.delete_doc("Contact", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Contact deleted successfully"}
        return {"status": "error", "message": f"Contact {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Contact Deletion Error")
        return {"status": "error", "message": str(e)}, 500
