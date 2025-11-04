import frappe


@frappe.whitelist()
def journal_entry_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Journal Entry",
        fields=["name", "cheque_no", "total_debit"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Journal Entry")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_journal_entries(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Journal Entry",
        fields=["name", "cheque_no", "total_debit"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Journal Entry")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_journal_entry(name):
    try:
        if frappe.db.exists("Journal Entry", name):
            doc = frappe.get_doc("Journal Entry", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Journal Entry {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Journal Entry Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_journal_entry(**kwargs):
    try:
        doc = frappe.new_doc("Journal Entry")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Journal Entry created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Journal Entry Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_journal_entry(name, **kwargs):
    try:
        if frappe.db.exists("Journal Entry", name):
            doc = frappe.get_doc("Journal Entry", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Journal Entry updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Journal Entry {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Journal Entry Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_journal_entry(name):
    try:
        if frappe.db.exists("Journal Entry", name):
            frappe.delete_doc("Journal Entry", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Journal Entry deleted successfully"}
        return {"status": "error", "message": f"Journal Entry {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Journal Entry Deletion Error")
        return {"status": "error", "message": str(e)}, 500
