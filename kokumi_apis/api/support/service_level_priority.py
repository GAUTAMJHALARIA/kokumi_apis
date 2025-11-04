import frappe


@frappe.whitelist()
def service_level_priority_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Service Level Priority",
        fields=["name", "priority", "default_priority", "response_time"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Service Level Priority")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_service_level_priorities(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Service Level Priority",
        fields=["name", "priority", "default_priority", "response_time"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Service Level Priority")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_service_level_priority(name):
    try:
        if frappe.db.exists("Service Level Priority", name):
            doc = frappe.get_doc("Service Level Priority", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Service Level Priority {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Service Level Priority Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_service_level_priority(**kwargs):
    try:
        doc = frappe.new_doc("Service Level Priority")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Service Level Priority created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Service Level Priority Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_service_level_priority(name, **kwargs):
    try:
        if frappe.db.exists("Service Level Priority", name):
            doc = frappe.get_doc("Service Level Priority", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Service Level Priority updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Service Level Priority {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Service Level Priority Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_service_level_priority(name):
    try:
        if frappe.db.exists("Service Level Priority", name):
            frappe.delete_doc("Service Level Priority", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Service Level Priority deleted successfully"}
        return {"status": "error", "message": f"Service Level Priority {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Service Level Priority Deletion Error")
        return {"status": "error", "message": str(e)}, 500
