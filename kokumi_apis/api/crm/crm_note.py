import frappe


@frappe.whitelist()
def crm_note_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "CRM Note",
        fields=["name", "note", "added_by", "added_on"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("CRM Note")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_crm_notes(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "CRM Note",
        fields=["name", "note", "added_by", "added_on"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("CRM Note")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_crm_note(name):
    try:
        if frappe.db.exists("CRM Note", name):
            doc = frappe.get_doc("CRM Note", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"CRM Note {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "CRM Note Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_crm_note(**kwargs):
    try:
        doc = frappe.new_doc("CRM Note")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "CRM Note created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "CRM Note Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_crm_note(name, **kwargs):
    try:
        if frappe.db.exists("CRM Note", name):
            doc = frappe.get_doc("CRM Note", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "CRM Note updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"CRM Note {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "CRM Note Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_crm_note(name):
    try:
        if frappe.db.exists("CRM Note", name):
            frappe.delete_doc("CRM Note", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "CRM Note deleted successfully"}
        return {"status": "error", "message": f"CRM Note {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "CRM Note Deletion Error")
        return {"status": "error", "message": str(e)}, 500
