import frappe


@frappe.whitelist()
def quality_inspection_parameter_group_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Quality Inspection Parameter Group",
        fields=["name", "group_name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Quality Inspection Parameter Group")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_quality_inspection_parameter_groups(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Quality Inspection Parameter Group",
        fields=["name", "group_name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Quality Inspection Parameter Group")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_quality_inspection_parameter_group(name):
    try:
        if frappe.db.exists("Quality Inspection Parameter Group", name):
            doc = frappe.get_doc("Quality Inspection Parameter Group", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Quality Inspection Parameter Group {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quality Inspection Parameter Group Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_quality_inspection_parameter_group(**kwargs):
    try:
        doc = frappe.new_doc("Quality Inspection Parameter Group")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Quality Inspection Parameter Group created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quality Inspection Parameter Group Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_quality_inspection_parameter_group(name, **kwargs):
    try:
        if frappe.db.exists("Quality Inspection Parameter Group", name):
            doc = frappe.get_doc("Quality Inspection Parameter Group", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Quality Inspection Parameter Group updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Quality Inspection Parameter Group {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quality Inspection Parameter Group Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_quality_inspection_parameter_group(name):
    try:
        if frappe.db.exists("Quality Inspection Parameter Group", name):
            frappe.delete_doc("Quality Inspection Parameter Group", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Quality Inspection Parameter Group deleted successfully"}
        return {"status": "error", "message": f"Quality Inspection Parameter Group {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quality Inspection Parameter Group Deletion Error")
        return {"status": "error", "message": str(e)}, 500
