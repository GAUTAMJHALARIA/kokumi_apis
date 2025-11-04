import frappe


@frappe.whitelist()
def campaign_email_schedule_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Campaign Email Schedule",
        fields=["name", "send_after_days", "email_template"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Campaign Email Schedule")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_campaign_email_schedules(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Campaign Email Schedule",
        fields=["name", "send_after_days", "email_template"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Campaign Email Schedule")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_campaign_email_schedule(name):
    try:
        if frappe.db.exists("Campaign Email Schedule", name):
            doc = frappe.get_doc("Campaign Email Schedule", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Campaign Email Schedule {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Campaign Email Schedule Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_campaign_email_schedule(**kwargs):
    try:
        doc = frappe.new_doc("Campaign Email Schedule")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Campaign Email Schedule created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Campaign Email Schedule Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_campaign_email_schedule(name, **kwargs):
    try:
        if frappe.db.exists("Campaign Email Schedule", name):
            doc = frappe.get_doc("Campaign Email Schedule", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Campaign Email Schedule updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Campaign Email Schedule {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Campaign Email Schedule Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_campaign_email_schedule(name):
    try:
        if frappe.db.exists("Campaign Email Schedule", name):
            frappe.delete_doc("Campaign Email Schedule", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Campaign Email Schedule deleted successfully"}
        return {"status": "error", "message": f"Campaign Email Schedule {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Campaign Email Schedule Deletion Error")
        return {"status": "error", "message": str(e)}, 500
