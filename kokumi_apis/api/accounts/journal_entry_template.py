import frappe


@frappe.whitelist()
def journal_entry_template_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Journal Entry Template",
        fields=["name", "voucher_type", "company"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Journal Entry Template")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_journal_entry_templates(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Journal Entry Template",
        fields=["name", "voucher_type", "company"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Journal Entry Template")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_journal_entry_template(name):
    try:
        if frappe.db.exists("Journal Entry Template", name):
            doc = frappe.get_doc("Journal Entry Template", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Journal Entry Template {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Journal Entry Template Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_journal_entry_template(**kwargs):
    try:
        doc = frappe.new_doc("Journal Entry Template")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Journal Entry Template created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Journal Entry Template Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_journal_entry_template(name, **kwargs):
    try:
        if frappe.db.exists("Journal Entry Template", name):
            doc = frappe.get_doc("Journal Entry Template", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Journal Entry Template updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Journal Entry Template {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Journal Entry Template Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_journal_entry_template(name):
    try:
        if frappe.db.exists("Journal Entry Template", name):
            frappe.delete_doc("Journal Entry Template", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Journal Entry Template deleted successfully"}
        return {"status": "error", "message": f"Journal Entry Template {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Journal Entry Template Deletion Error")
        return {"status": "error", "message": str(e)}, 500
