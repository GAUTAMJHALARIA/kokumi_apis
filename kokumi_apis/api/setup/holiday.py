import frappe


@frappe.whitelist()
def holiday_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Holiday",
        fields=["name", "holiday_date", "description"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Holiday")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_holidays(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Holiday",
        fields=["name", "holiday_date", "description"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Holiday")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_holiday(name):
    try:
        if frappe.db.exists("Holiday", name):
            doc = frappe.get_doc("Holiday", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Holiday {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Holiday Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_holiday(**kwargs):
    try:
        doc = frappe.new_doc("Holiday")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Holiday created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Holiday Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_holiday(name, **kwargs):
    try:
        if frappe.db.exists("Holiday", name):
            doc = frappe.get_doc("Holiday", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Holiday updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Holiday {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Holiday Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_holiday(name):
    try:
        if frappe.db.exists("Holiday", name):
            frappe.delete_doc("Holiday", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Holiday deleted successfully"}
        return {"status": "error", "message": f"Holiday {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Holiday Deletion Error")
        return {"status": "error", "message": str(e)}, 500
