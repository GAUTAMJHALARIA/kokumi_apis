import frappe


@frappe.whitelist()
def process_deferred_accounting_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Process Deferred Accounting",
        fields=["name", "type", "start_date", "end_date", "posting_date"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Process Deferred Accounting")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_process_deferred_accountings(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Process Deferred Accounting",
        fields=["name", "type", "start_date", "end_date", "posting_date"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Process Deferred Accounting")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_process_deferred_accounting(name):
    try:
        if frappe.db.exists("Process Deferred Accounting", name):
            doc = frappe.get_doc("Process Deferred Accounting", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Process Deferred Accounting {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Process Deferred Accounting Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_process_deferred_accounting(**kwargs):
    try:
        doc = frappe.new_doc("Process Deferred Accounting")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Process Deferred Accounting created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Process Deferred Accounting Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_process_deferred_accounting(name, **kwargs):
    try:
        if frappe.db.exists("Process Deferred Accounting", name):
            doc = frappe.get_doc("Process Deferred Accounting", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Process Deferred Accounting updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Process Deferred Accounting {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Process Deferred Accounting Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_process_deferred_accounting(name):
    try:
        if frappe.db.exists("Process Deferred Accounting", name):
            frappe.delete_doc("Process Deferred Accounting", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Process Deferred Accounting deleted successfully"}
        return {"status": "error", "message": f"Process Deferred Accounting {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Process Deferred Accounting Deletion Error")
        return {"status": "error", "message": str(e)}, 500
