import frappe


@frappe.whitelist()
def module_profile_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Module Profile",
        fields=["name", "module_profile_name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Module Profile")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_module_profiles(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Module Profile",
        fields=["name", "module_profile_name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Module Profile")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_module_profile(name):
    try:
        if frappe.db.exists("Module Profile", name):
            doc = frappe.get_doc("Module Profile", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Module Profile {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Module Profile Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_module_profile(**kwargs):
    try:
        doc = frappe.new_doc("Module Profile")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Module Profile created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Module Profile Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_module_profile(name, **kwargs):
    try:
        if frappe.db.exists("Module Profile", name):
            doc = frappe.get_doc("Module Profile", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Module Profile updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Module Profile {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Module Profile Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_module_profile(name):
    try:
        if frappe.db.exists("Module Profile", name):
            frappe.delete_doc("Module Profile", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Module Profile deleted successfully"}
        return {"status": "error", "message": f"Module Profile {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Module Profile Deletion Error")
        return {"status": "error", "message": str(e)}, 500
