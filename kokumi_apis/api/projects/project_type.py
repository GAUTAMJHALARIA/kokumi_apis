import frappe


@frappe.whitelist()
def project_type_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Project Type",
        fields=["name", "project_type"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Project Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_project_types(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Project Type",
        fields=["name", "project_type"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Project Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_project_type(name):
    try:
        if frappe.db.exists("Project Type", name):
            doc = frappe.get_doc("Project Type", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Project Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Project Type Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_project_type(**kwargs):
    try:
        doc = frappe.new_doc("Project Type")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Project Type created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Project Type Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_project_type(name, **kwargs):
    try:
        if frappe.db.exists("Project Type", name):
            doc = frappe.get_doc("Project Type", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Project Type updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Project Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Project Type Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_project_type(name):
    try:
        if frappe.db.exists("Project Type", name):
            frappe.delete_doc("Project Type", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Project Type deleted successfully"}
        return {"status": "error", "message": f"Project Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Project Type Deletion Error")
        return {"status": "error", "message": str(e)}, 500
