import frappe


@frappe.whitelist()
def project_user_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Project User",
        fields=["name", "user", "full_name", "view_attachments"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Project User")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_project_users(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Project User",
        fields=["name", "user", "full_name", "view_attachments"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Project User")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_project_user(name):
    try:
        if frappe.db.exists("Project User", name):
            doc = frappe.get_doc("Project User", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Project User {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Project User Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_project_user(**kwargs):
    try:
        doc = frappe.new_doc("Project User")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Project User created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Project User Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_project_user(name, **kwargs):
    try:
        if frappe.db.exists("Project User", name):
            doc = frappe.get_doc("Project User", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Project User updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Project User {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Project User Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_project_user(name):
    try:
        if frappe.db.exists("Project User", name):
            frappe.delete_doc("Project User", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Project User deleted successfully"}
        return {"status": "error", "message": f"Project User {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Project User Deletion Error")
        return {"status": "error", "message": str(e)}, 500
