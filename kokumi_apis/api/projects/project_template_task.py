import frappe


@frappe.whitelist()
def project_template_task_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Project Template Task",
        fields=["name", "task", "subject"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Project Template Task")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_project_template_tasks(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Project Template Task",
        fields=["name", "task", "subject"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Project Template Task")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_project_template_task(name):
    try:
        if frappe.db.exists("Project Template Task", name):
            doc = frappe.get_doc("Project Template Task", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Project Template Task {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Project Template Task Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_project_template_task(**kwargs):
    try:
        doc = frappe.new_doc("Project Template Task")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Project Template Task created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Project Template Task Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_project_template_task(name, **kwargs):
    try:
        if frappe.db.exists("Project Template Task", name):
            doc = frappe.get_doc("Project Template Task", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Project Template Task updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Project Template Task {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Project Template Task Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_project_template_task(name):
    try:
        if frappe.db.exists("Project Template Task", name):
            frappe.delete_doc("Project Template Task", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Project Template Task deleted successfully"}
        return {"status": "error", "message": f"Project Template Task {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Project Template Task Deletion Error")
        return {"status": "error", "message": str(e)}, 500
