import frappe


@frappe.whitelist()
def job_card_scheduled_time_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Job Card Scheduled Time",
        fields=["name", "from_time", "to_time", "time_in_mins"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Job Card Scheduled Time")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_job_card_scheduled_times(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Job Card Scheduled Time",
        fields=["name", "from_time", "to_time", "time_in_mins"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Job Card Scheduled Time")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_job_card_scheduled_time(name):
    try:
        if frappe.db.exists("Job Card Scheduled Time", name):
            doc = frappe.get_doc("Job Card Scheduled Time", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Job Card Scheduled Time {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Job Card Scheduled Time Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_job_card_scheduled_time(**kwargs):
    try:
        doc = frappe.new_doc("Job Card Scheduled Time")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Job Card Scheduled Time created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Job Card Scheduled Time Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_job_card_scheduled_time(name, **kwargs):
    try:
        if frappe.db.exists("Job Card Scheduled Time", name):
            doc = frappe.get_doc("Job Card Scheduled Time", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Job Card Scheduled Time updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Job Card Scheduled Time {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Job Card Scheduled Time Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_job_card_scheduled_time(name):
    try:
        if frappe.db.exists("Job Card Scheduled Time", name):
            frappe.delete_doc("Job Card Scheduled Time", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Job Card Scheduled Time deleted successfully"}
        return {"status": "error", "message": f"Job Card Scheduled Time {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Job Card Scheduled Time Deletion Error")
        return {"status": "error", "message": str(e)}, 500
