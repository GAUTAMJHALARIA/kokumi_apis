import frappe


@frappe.whitelist()
def party_account_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Party Account",
        fields=["name", "company", "account"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Party Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_party_accounts(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Party Account",
        fields=["name", "company", "account"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Party Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_party_account(name):
    try:
        if frappe.db.exists("Party Account", name):
            doc = frappe.get_doc("Party Account", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Party Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Party Account Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_party_account(**kwargs):
    try:
        doc = frappe.new_doc("Party Account")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Party Account created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Party Account Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_party_account(name, **kwargs):
    try:
        if frappe.db.exists("Party Account", name):
            doc = frappe.get_doc("Party Account", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Party Account updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Party Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Party Account Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_party_account(name):
    try:
        if frappe.db.exists("Party Account", name):
            frappe.delete_doc("Party Account", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Party Account deleted successfully"}
        return {"status": "error", "message": f"Party Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Party Account Deletion Error")
        return {"status": "error", "message": str(e)}, 500
