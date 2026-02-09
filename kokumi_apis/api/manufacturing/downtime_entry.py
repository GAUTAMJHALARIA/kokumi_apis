import frappe


@frappe.whitelist()
def downtime_entry_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Downtime Entry",
        fields=["name", "workstation", "from_time", "to_time"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Downtime Entry")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_downtime_entries(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Downtime Entry",
        fields=["name", "workstation", "from_time", "to_time", "downtime_reason", "stop_reason"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Downtime Entry")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_downtime_entry(name):
    try:
        if frappe.db.exists("Downtime Entry", name):
            doc = frappe.get_doc("Downtime Entry", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Downtime Entry {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Downtime Entry Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_downtime_entry(**kwargs):
    try:
        doc = frappe.new_doc("Downtime Entry")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Downtime Entry created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Downtime Entry Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_downtime_entry(name, **kwargs):
    try:
        if frappe.db.exists("Downtime Entry", name):
            doc = frappe.get_doc("Downtime Entry", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Downtime Entry updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Downtime Entry {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Downtime Entry Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_downtime_entry(name):
    try:
        if frappe.db.exists("Downtime Entry", name):
            frappe.delete_doc("Downtime Entry", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Downtime Entry deleted successfully"}
        return {"status": "error", "message": f"Downtime Entry {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Downtime Entry Deletion Error")
        return {"status": "error", "message": str(e)}, 500
