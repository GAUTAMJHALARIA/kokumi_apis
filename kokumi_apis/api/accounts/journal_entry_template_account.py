import frappe


@frappe.whitelist()
def journal_entry_template_account_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Journal Entry Template Account",
        fields=["name", "account"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Journal Entry Template Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_journal_entry_template_accounts(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Journal Entry Template Account",
        fields=["name", "account"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Journal Entry Template Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_journal_entry_template_account(name):
    try:
        if frappe.db.exists("Journal Entry Template Account", name):
            doc = frappe.get_doc("Journal Entry Template Account", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Journal Entry Template Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Journal Entry Template Account Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_journal_entry_template_account(**kwargs):
    try:
        doc = frappe.new_doc("Journal Entry Template Account")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Journal Entry Template Account created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Journal Entry Template Account Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_journal_entry_template_account(name, **kwargs):
    try:
        if frappe.db.exists("Journal Entry Template Account", name):
            doc = frappe.get_doc("Journal Entry Template Account", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Journal Entry Template Account updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Journal Entry Template Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Journal Entry Template Account Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_journal_entry_template_account(name):
    try:
        if frappe.db.exists("Journal Entry Template Account", name):
            frappe.delete_doc("Journal Entry Template Account", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Journal Entry Template Account deleted successfully"}
        return {"status": "error", "message": f"Journal Entry Template Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Journal Entry Template Account Deletion Error")
        return {"status": "error", "message": str(e)}, 500
