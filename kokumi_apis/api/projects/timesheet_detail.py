import frappe


@frappe.whitelist()
def timesheet_detail_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Timesheet Detail",
        fields=["name", "activity_type", "from_time", "hours", "project"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Timesheet Detail")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_timesheet_details(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Timesheet Detail",
        fields=["name", "activity_type", "from_time", "hours", "project", "is_billable"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Timesheet Detail")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_timesheet_detail(name):
    try:
        if frappe.db.exists("Timesheet Detail", name):
            doc = frappe.get_doc("Timesheet Detail", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Timesheet Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Timesheet Detail Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_timesheet_detail(**kwargs):
    try:
        doc = frappe.new_doc("Timesheet Detail")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Timesheet Detail created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Timesheet Detail Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_timesheet_detail(name, **kwargs):
    try:
        if frappe.db.exists("Timesheet Detail", name):
            doc = frappe.get_doc("Timesheet Detail", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Timesheet Detail updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Timesheet Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Timesheet Detail Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_timesheet_detail(name):
    try:
        if frappe.db.exists("Timesheet Detail", name):
            frappe.delete_doc("Timesheet Detail", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Timesheet Detail deleted successfully"}
        return {"status": "error", "message": f"Timesheet Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Timesheet Detail Deletion Error")
        return {"status": "error", "message": str(e)}, 500
