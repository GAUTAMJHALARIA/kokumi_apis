import frappe


@frappe.whitelist()
def user_email_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "User Email",
        fields=["name", "email_account", "awaiting_password", "used_oauth"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("User Email")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_user_emails(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "User Email",
        fields=["name", "email_account", "awaiting_password", "used_oauth"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("User Email")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_user_email(name):
    try:
        if frappe.db.exists("User Email", name):
            doc = frappe.get_doc("User Email", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"User Email {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "User Email Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_user_email(**kwargs):
    try:
        doc = frappe.new_doc("User Email")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "User Email created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "User Email Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_user_email(name, **kwargs):
    try:
        if frappe.db.exists("User Email", name):
            doc = frappe.get_doc("User Email", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "User Email updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"User Email {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "User Email Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_user_email(name):
    try:
        if frappe.db.exists("User Email", name):
            frappe.delete_doc("User Email", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "User Email deleted successfully"}
        return {"status": "error", "message": f"User Email {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "User Email Deletion Error")
        return {"status": "error", "message": str(e)}, 500
