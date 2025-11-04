import frappe


@frappe.whitelist()
def journal_entry_account_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Journal Entry Account",
        fields=["name", "account", "party_type", "party", "debit_in_account_currency"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Journal Entry Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_journal_entry_accounts(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Journal Entry Account",
        fields=["name", "account", "party_type", "party", "debit_in_account_currency", "credit_in_account_currency", "reference_name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Journal Entry Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_journal_entry_account(name):
    try:
        if frappe.db.exists("Journal Entry Account", name):
            doc = frappe.get_doc("Journal Entry Account", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Journal Entry Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Journal Entry Account Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_journal_entry_account(**kwargs):
    try:
        doc = frappe.new_doc("Journal Entry Account")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Journal Entry Account created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Journal Entry Account Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_journal_entry_account(name, **kwargs):
    try:
        if frappe.db.exists("Journal Entry Account", name):
            doc = frappe.get_doc("Journal Entry Account", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Journal Entry Account updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Journal Entry Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Journal Entry Account Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_journal_entry_account(name):
    try:
        if frappe.db.exists("Journal Entry Account", name):
            frappe.delete_doc("Journal Entry Account", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Journal Entry Account deleted successfully"}
        return {"status": "error", "message": f"Journal Entry Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Journal Entry Account Deletion Error")
        return {"status": "error", "message": str(e)}, 500
