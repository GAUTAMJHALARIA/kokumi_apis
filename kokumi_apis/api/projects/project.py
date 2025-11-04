import frappe


@frappe.whitelist()
def project_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Project",
        fields=["name", "project_type", "expected_end_date", "estimated_costing"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Project")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_projects(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Project",
        fields=["name", "project_type", "expected_end_date", "estimated_costing"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Project")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_project(name):
    try:
        if frappe.db.exists("Project", name):
            doc = frappe.get_doc("Project", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Project {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Project Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_project(**kwargs):
    try:
        doc = frappe.new_doc("Project")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Project created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Project Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_project(name, **kwargs):
    try:
        if frappe.db.exists("Project", name):
            doc = frappe.get_doc("Project", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Project updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Project {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Project Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_project(name):
    try:
        if frappe.db.exists("Project", name):
            frappe.delete_doc("Project", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Project deleted successfully"}
        return {"status": "error", "message": f"Project {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Project Deletion Error")
        return {"status": "error", "message": str(e)}, 500
