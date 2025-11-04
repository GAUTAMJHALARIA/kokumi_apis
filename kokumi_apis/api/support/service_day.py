import frappe


@frappe.whitelist()
def service_day_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Service Day",
        fields=["name", "workday", "start_time", "end_time"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Service Day")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_service_days(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Service Day",
        fields=["name", "workday", "start_time", "end_time"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Service Day")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_service_day(name):
    try:
        if frappe.db.exists("Service Day", name):
            doc = frappe.get_doc("Service Day", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Service Day {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Service Day Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_service_day(**kwargs):
    try:
        doc = frappe.new_doc("Service Day")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Service Day created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Service Day Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_service_day(name, **kwargs):
    try:
        if frappe.db.exists("Service Day", name):
            doc = frappe.get_doc("Service Day", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Service Day updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Service Day {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Service Day Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_service_day(name):
    try:
        if frappe.db.exists("Service Day", name):
            frappe.delete_doc("Service Day", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Service Day deleted successfully"}
        return {"status": "error", "message": f"Service Day {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Service Day Deletion Error")
        return {"status": "error", "message": str(e)}, 500
