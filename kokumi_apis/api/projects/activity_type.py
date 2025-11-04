import frappe


@frappe.whitelist()
def activity_type_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Activity Type",
        fields=["name", "activity_type"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Activity Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_activity_types(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Activity Type",
        fields=["name", "activity_type"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Activity Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_activity_type(name):
    try:
        if frappe.db.exists("Activity Type", name):
            doc = frappe.get_doc("Activity Type", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Activity Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Activity Type Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_activity_type(**kwargs):
    try:
        doc = frappe.new_doc("Activity Type")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Activity Type created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Activity Type Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_activity_type(name, **kwargs):
    try:
        if frappe.db.exists("Activity Type", name):
            doc = frappe.get_doc("Activity Type", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Activity Type updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Activity Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Activity Type Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_activity_type(name):
    try:
        if frappe.db.exists("Activity Type", name):
            frappe.delete_doc("Activity Type", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Activity Type deleted successfully"}
        return {"status": "error", "message": f"Activity Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Activity Type Deletion Error")
        return {"status": "error", "message": str(e)}, 500
