import frappe


@frappe.whitelist()
def task_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Task",
        fields=["name", "project", "is_group", "status", "priority"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Task")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_tasks(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Task",
        fields=["name", "project", "is_group", "status", "priority", "is_milestone"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Task")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_task(name):
    try:
        if frappe.db.exists("Task", name):
            doc = frappe.get_doc("Task", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Task {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Task Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_task(**kwargs):
    try:
        doc = frappe.new_doc("Task")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Task created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Task Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_task(name, **kwargs):
    try:
        if frappe.db.exists("Task", name):
            doc = frappe.get_doc("Task", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Task updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Task {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Task Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_task(name):
    try:
        if frappe.db.exists("Task", name):
            frappe.delete_doc("Task", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Task deleted successfully"}
        return {"status": "error", "message": f"Task {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Task Deletion Error")
        return {"status": "error", "message": str(e)}, 500
