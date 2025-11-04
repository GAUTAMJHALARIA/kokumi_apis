import frappe


@frappe.whitelist()
def contact_phone_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Contact Phone",
        fields=["name", "phone", "is_primary_phone", "is_primary_mobile_no"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Contact Phone")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_contact_phones(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Contact Phone",
        fields=["name", "phone", "is_primary_phone", "is_primary_mobile_no"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Contact Phone")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_contact_phone(name):
    try:
        if frappe.db.exists("Contact Phone", name):
            doc = frappe.get_doc("Contact Phone", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Contact Phone {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Contact Phone Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_contact_phone(**kwargs):
    try:
        doc = frappe.new_doc("Contact Phone")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Contact Phone created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Contact Phone Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_contact_phone(name, **kwargs):
    try:
        if frappe.db.exists("Contact Phone", name):
            doc = frappe.get_doc("Contact Phone", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Contact Phone updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Contact Phone {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Contact Phone Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_contact_phone(name):
    try:
        if frappe.db.exists("Contact Phone", name):
            frappe.delete_doc("Contact Phone", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Contact Phone deleted successfully"}
        return {"status": "error", "message": f"Contact Phone {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Contact Phone Deletion Error")
        return {"status": "error", "message": str(e)}, 500
