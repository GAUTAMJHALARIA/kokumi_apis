import frappe


@frappe.whitelist()
def auto_repeat_day_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Auto Repeat Day",
        fields=["name", "day"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Auto Repeat Day")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_auto_repeat_days(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Auto Repeat Day",
        fields=["name", "day"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Auto Repeat Day")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_auto_repeat_day(name):
    try:
        if frappe.db.exists("Auto Repeat Day", name):
            doc = frappe.get_doc("Auto Repeat Day", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Auto Repeat Day {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Auto Repeat Day Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_auto_repeat_day(**kwargs):
    try:
        doc = frappe.new_doc("Auto Repeat Day")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Auto Repeat Day created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Auto Repeat Day Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_auto_repeat_day(name, **kwargs):
    try:
        if frappe.db.exists("Auto Repeat Day", name):
            doc = frappe.get_doc("Auto Repeat Day", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Auto Repeat Day updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Auto Repeat Day {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Auto Repeat Day Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_auto_repeat_day(name):
    try:
        if frappe.db.exists("Auto Repeat Day", name):
            frappe.delete_doc("Auto Repeat Day", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Auto Repeat Day deleted successfully"}
        return {"status": "error", "message": f"Auto Repeat Day {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Auto Repeat Day Deletion Error")
        return {"status": "error", "message": str(e)}, 500
