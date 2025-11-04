import frappe


@frappe.whitelist()
def sub_operation_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Sub Operation",
        fields=["name", "operation", "time_in_mins"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Sub Operation")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_sub_operations(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Sub Operation",
        fields=["name", "operation", "time_in_mins"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Sub Operation")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_sub_operation(name):
    try:
        if frappe.db.exists("Sub Operation", name):
            doc = frappe.get_doc("Sub Operation", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Sub Operation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sub Operation Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_sub_operation(**kwargs):
    try:
        doc = frappe.new_doc("Sub Operation")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Sub Operation created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sub Operation Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_sub_operation(name, **kwargs):
    try:
        if frappe.db.exists("Sub Operation", name):
            doc = frappe.get_doc("Sub Operation", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Sub Operation updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Sub Operation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sub Operation Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_sub_operation(name):
    try:
        if frappe.db.exists("Sub Operation", name):
            frappe.delete_doc("Sub Operation", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Sub Operation deleted successfully"}
        return {"status": "error", "message": f"Sub Operation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sub Operation Deletion Error")
        return {"status": "error", "message": str(e)}, 500
