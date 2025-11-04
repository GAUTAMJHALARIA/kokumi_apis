import frappe


@frappe.whitelist()
def designation_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Designation",
        fields=["name", "designation_name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Designation")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_designations(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Designation",
        fields=["name", "designation_name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Designation")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_designation(name):
    try:
        if frappe.db.exists("Designation", name):
            doc = frappe.get_doc("Designation", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Designation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Designation Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_designation(**kwargs):
    try:
        doc = frappe.new_doc("Designation")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Designation created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Designation Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_designation(name, **kwargs):
    try:
        if frappe.db.exists("Designation", name):
            doc = frappe.get_doc("Designation", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Designation updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Designation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Designation Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_designation(name):
    try:
        if frappe.db.exists("Designation", name):
            frappe.delete_doc("Designation", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Designation deleted successfully"}
        return {"status": "error", "message": f"Designation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Designation Deletion Error")
        return {"status": "error", "message": str(e)}, 500
