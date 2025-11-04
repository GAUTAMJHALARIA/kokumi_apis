import frappe


@frappe.whitelist()
def delivery_note_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Delivery Note",
        fields=["name", "grand_total", "per_installed"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Delivery Note")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_delivery_notes(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Delivery Note",
        fields=["name", "grand_total", "per_installed"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Delivery Note")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_delivery_note(name):
    try:
        if frappe.db.exists("Delivery Note", name):
            doc = frappe.get_doc("Delivery Note", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Delivery Note {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Delivery Note Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_delivery_note(**kwargs):
    try:
        doc = frappe.new_doc("Delivery Note")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Delivery Note created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Delivery Note Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_delivery_note(name, **kwargs):
    try:
        if frappe.db.exists("Delivery Note", name):
            doc = frappe.get_doc("Delivery Note", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Delivery Note updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Delivery Note {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Delivery Note Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_delivery_note(name):
    try:
        if frappe.db.exists("Delivery Note", name):
            frappe.delete_doc("Delivery Note", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Delivery Note deleted successfully"}
        return {"status": "error", "message": f"Delivery Note {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Delivery Note Deletion Error")
        return {"status": "error", "message": str(e)}, 500
