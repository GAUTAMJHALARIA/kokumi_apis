import frappe


@frappe.whitelist()
def sms_center_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "SMS Center",
        fields=["name", "message", "send_to"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("SMS Center")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_sms_centers(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "SMS Center",
        fields=["name", "message", "send_to", "total_characters", "total_messages"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("SMS Center")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_sms_center(name):
    try:
        if frappe.db.exists("SMS Center", name):
            doc = frappe.get_doc("SMS Center", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"SMS Center {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "SMS Center Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_sms_center(**kwargs):
    try:
        doc = frappe.new_doc("SMS Center")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "SMS Center created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "SMS Center Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_sms_center(name, **kwargs):
    try:
        if frappe.db.exists("SMS Center", name):
            doc = frappe.get_doc("SMS Center", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "SMS Center updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"SMS Center {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "SMS Center Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_sms_center(name):
    try:
        if frappe.db.exists("SMS Center", name):
            frappe.delete_doc("SMS Center", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "SMS Center deleted successfully"}
        return {"status": "error", "message": f"SMS Center {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "SMS Center Deletion Error")
        return {"status": "error", "message": str(e)}, 500
