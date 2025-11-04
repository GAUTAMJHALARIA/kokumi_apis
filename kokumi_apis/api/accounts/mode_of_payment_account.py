import frappe


@frappe.whitelist()
def mode_of_payment_account_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Mode of Payment Account",
        fields=["name", "company", "default_account"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Mode of Payment Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_mode_of_payment_accounts(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Mode of Payment Account",
        fields=["name", "company", "default_account"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Mode of Payment Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_mode_of_payment_account(name):
    try:
        if frappe.db.exists("Mode of Payment Account", name):
            doc = frappe.get_doc("Mode of Payment Account", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Mode of Payment Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Mode of Payment Account Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_mode_of_payment_account(**kwargs):
    try:
        doc = frappe.new_doc("Mode of Payment Account")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Mode of Payment Account created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Mode of Payment Account Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_mode_of_payment_account(name, **kwargs):
    try:
        if frappe.db.exists("Mode of Payment Account", name):
            doc = frappe.get_doc("Mode of Payment Account", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Mode of Payment Account updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Mode of Payment Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Mode of Payment Account Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_mode_of_payment_account(name):
    try:
        if frappe.db.exists("Mode of Payment Account", name):
            frappe.delete_doc("Mode of Payment Account", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Mode of Payment Account deleted successfully"}
        return {"status": "error", "message": f"Mode of Payment Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Mode of Payment Account Deletion Error")
        return {"status": "error", "message": str(e)}, 500
