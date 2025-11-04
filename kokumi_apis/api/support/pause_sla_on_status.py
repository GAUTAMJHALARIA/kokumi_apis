import frappe


@frappe.whitelist()
def pause_sla_on_status_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Pause SLA On Status",
        fields=["name", "status"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Pause SLA On Status")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pause_sla_on_statuses(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Pause SLA On Status",
        fields=["name", "status"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Pause SLA On Status")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pause_sla_on_status(name):
    try:
        if frappe.db.exists("Pause SLA On Status", name):
            doc = frappe.get_doc("Pause SLA On Status", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Pause SLA On Status {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pause SLA On Status Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_pause_sla_on_status(**kwargs):
    try:
        doc = frappe.new_doc("Pause SLA On Status")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Pause SLA On Status created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pause SLA On Status Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_pause_sla_on_status(name, **kwargs):
    try:
        if frappe.db.exists("Pause SLA On Status", name):
            doc = frappe.get_doc("Pause SLA On Status", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Pause SLA On Status updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Pause SLA On Status {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pause SLA On Status Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_pause_sla_on_status(name):
    try:
        if frappe.db.exists("Pause SLA On Status", name):
            frappe.delete_doc("Pause SLA On Status", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Pause SLA On Status deleted successfully"}
        return {"status": "error", "message": f"Pause SLA On Status {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pause SLA On Status Deletion Error")
        return {"status": "error", "message": str(e)}, 500
