import frappe


@frappe.whitelist()
def email_account_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Email Account",
        fields=["name", "email_id", "domain"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Email Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_email_accounts(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Email Account",
        fields=["name", "email_id", "domain"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Email Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_email_account(name):
    try:
        if frappe.db.exists("Email Account", name):
            doc = frappe.get_doc("Email Account", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Email Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Email Account Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_email_account(**kwargs):
    try:
        doc = frappe.new_doc("Email Account")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Email Account created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Email Account Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_email_account(name, **kwargs):
    try:
        if frappe.db.exists("Email Account", name):
            doc = frappe.get_doc("Email Account", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Email Account updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Email Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Email Account Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_email_account(name):
    try:
        if frappe.db.exists("Email Account", name):
            frappe.delete_doc("Email Account", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Email Account deleted successfully"}
        return {"status": "error", "message": f"Email Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Email Account Deletion Error")
        return {"status": "error", "message": str(e)}, 500
