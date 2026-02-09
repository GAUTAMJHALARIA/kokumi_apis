import frappe


@frappe.whitelist()
def installation_note_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Installation Note",
        fields=["name", "customer", "posting_date", "status"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Installation Note")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_installation_notes(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Installation Note",
        fields=["name", "customer", "posting_date", "status", "territory", "company"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Installation Note")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_installation_note(name):
    try:
        if frappe.db.exists("Installation Note", name):
            doc = frappe.get_doc("Installation Note", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Installation Note {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Installation Note Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_installation_note(**kwargs):
    try:
        doc = frappe.new_doc("Installation Note")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Installation Note created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Installation Note Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_installation_note(name, **kwargs):
    try:
        if frappe.db.exists("Installation Note", name):
            doc = frappe.get_doc("Installation Note", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Installation Note updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Installation Note {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Installation Note Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_installation_note(name):
    try:
        if frappe.db.exists("Installation Note", name):
            frappe.delete_doc("Installation Note", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Installation Note deleted successfully"}
        return {"status": "error", "message": f"Installation Note {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Installation Note Deletion Error")
        return {"status": "error", "message": str(e)}, 500
