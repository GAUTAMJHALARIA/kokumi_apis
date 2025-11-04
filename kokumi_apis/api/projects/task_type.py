import frappe


@frappe.whitelist()
def task_type_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Task Type",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Task Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_task_types(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Task Type",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Task Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_task_type(name):
    try:
        if frappe.db.exists("Task Type", name):
            doc = frappe.get_doc("Task Type", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Task Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Task Type Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_task_type(**kwargs):
    try:
        doc = frappe.new_doc("Task Type")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Task Type created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Task Type Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_task_type(name, **kwargs):
    try:
        if frappe.db.exists("Task Type", name):
            doc = frappe.get_doc("Task Type", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Task Type updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Task Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Task Type Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_task_type(name):
    try:
        if frappe.db.exists("Task Type", name):
            frappe.delete_doc("Task Type", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Task Type deleted successfully"}
        return {"status": "error", "message": f"Task Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Task Type Deletion Error")
        return {"status": "error", "message": str(e)}, 500
