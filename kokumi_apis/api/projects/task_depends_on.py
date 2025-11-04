import frappe


@frappe.whitelist()
def task_depends_on_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Task Depends On",
        fields=["name", "task", "subject"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Task Depends On")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_task_depends_ons(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Task Depends On",
        fields=["name", "task", "subject"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Task Depends On")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_task_depends_on(name):
    try:
        if frappe.db.exists("Task Depends On", name):
            doc = frappe.get_doc("Task Depends On", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Task Depends On {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Task Depends On Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_task_depends_on(**kwargs):
    try:
        doc = frappe.new_doc("Task Depends On")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Task Depends On created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Task Depends On Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_task_depends_on(name, **kwargs):
    try:
        if frappe.db.exists("Task Depends On", name):
            doc = frappe.get_doc("Task Depends On", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Task Depends On updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Task Depends On {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Task Depends On Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_task_depends_on(name):
    try:
        if frappe.db.exists("Task Depends On", name):
            frappe.delete_doc("Task Depends On", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Task Depends On deleted successfully"}
        return {"status": "error", "message": f"Task Depends On {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Task Depends On Deletion Error")
        return {"status": "error", "message": str(e)}, 500
