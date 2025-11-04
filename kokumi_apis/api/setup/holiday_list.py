import frappe


@frappe.whitelist()
def holiday_list_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Holiday List",
        fields=["name", "from_date", "to_date", "total_holidays"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Holiday List")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_holiday_lists(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Holiday List",
        fields=["name", "from_date", "to_date", "total_holidays"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Holiday List")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_holiday_list(name):
    try:
        if frappe.db.exists("Holiday List", name):
            doc = frappe.get_doc("Holiday List", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Holiday List {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Holiday List Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_holiday_list(**kwargs):
    try:
        doc = frappe.new_doc("Holiday List")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Holiday List created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Holiday List Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_holiday_list(name, **kwargs):
    try:
        if frappe.db.exists("Holiday List", name):
            doc = frappe.get_doc("Holiday List", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Holiday List updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Holiday List {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Holiday List Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_holiday_list(name):
    try:
        if frappe.db.exists("Holiday List", name):
            frappe.delete_doc("Holiday List", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Holiday List deleted successfully"}
        return {"status": "error", "message": f"Holiday List {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Holiday List Deletion Error")
        return {"status": "error", "message": str(e)}, 500
