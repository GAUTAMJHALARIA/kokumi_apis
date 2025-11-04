import frappe


@frappe.whitelist()
def job_card_time_log_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Job Card Time Log",
        fields=["name", "from_time", "to_time", "time_in_mins", "completed_qty"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Job Card Time Log")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_job_card_time_logs(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Job Card Time Log",
        fields=["name", "from_time", "to_time", "time_in_mins", "completed_qty", "employee"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Job Card Time Log")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_job_card_time_log(name):
    try:
        if frappe.db.exists("Job Card Time Log", name):
            doc = frappe.get_doc("Job Card Time Log", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Job Card Time Log {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Job Card Time Log Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_job_card_time_log(**kwargs):
    try:
        doc = frappe.new_doc("Job Card Time Log")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Job Card Time Log created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Job Card Time Log Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_job_card_time_log(name, **kwargs):
    try:
        if frappe.db.exists("Job Card Time Log", name):
            doc = frappe.get_doc("Job Card Time Log", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Job Card Time Log updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Job Card Time Log {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Job Card Time Log Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_job_card_time_log(name):
    try:
        if frappe.db.exists("Job Card Time Log", name):
            frappe.delete_doc("Job Card Time Log", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Job Card Time Log deleted successfully"}
        return {"status": "error", "message": f"Job Card Time Log {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Job Card Time Log Deletion Error")
        return {"status": "error", "message": str(e)}, 500
