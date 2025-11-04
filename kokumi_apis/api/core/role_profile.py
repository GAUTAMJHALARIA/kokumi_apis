import frappe


@frappe.whitelist()
def role_profile_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Role Profile",
        fields=["name", "role_profile"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Role Profile")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_role_profiles(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Role Profile",
        fields=["name", "role_profile"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Role Profile")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_role_profile(name):
    try:
        if frappe.db.exists("Role Profile", name):
            doc = frappe.get_doc("Role Profile", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Role Profile {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Role Profile Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_role_profile(**kwargs):
    try:
        doc = frappe.new_doc("Role Profile")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Role Profile created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Role Profile Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_role_profile(name, **kwargs):
    try:
        if frappe.db.exists("Role Profile", name):
            doc = frappe.get_doc("Role Profile", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Role Profile updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Role Profile {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Role Profile Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_role_profile(name):
    try:
        if frappe.db.exists("Role Profile", name):
            frappe.delete_doc("Role Profile", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Role Profile deleted successfully"}
        return {"status": "error", "message": f"Role Profile {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Role Profile Deletion Error")
        return {"status": "error", "message": str(e)}, 500
