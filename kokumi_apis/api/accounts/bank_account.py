import frappe


@frappe.whitelist()
def bank_account_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Bank Account",
        fields=["name", "account_name", "account", "company", "iban"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Bank Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bank_accounts(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Bank Account",
        fields=["name", "account_name", "account", "company", "iban", "bank_account_no"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Bank Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bank_account(name):
    try:
        if frappe.db.exists("Bank Account", name):
            doc = frappe.get_doc("Bank Account", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Bank Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Account Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_bank_account(**kwargs):
    try:
        doc = frappe.new_doc("Bank Account")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Bank Account created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Account Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_bank_account(name, **kwargs):
    try:
        if frappe.db.exists("Bank Account", name):
            doc = frappe.get_doc("Bank Account", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Bank Account updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Bank Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Account Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_bank_account(name):
    try:
        if frappe.db.exists("Bank Account", name):
            frappe.delete_doc("Bank Account", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Bank Account deleted successfully"}
        return {"status": "error", "message": f"Bank Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Account Deletion Error")
        return {"status": "error", "message": str(e)}, 500
