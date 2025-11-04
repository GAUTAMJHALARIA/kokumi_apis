import frappe


@frappe.whitelist()
def quality_inspection_parameter_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Quality Inspection Parameter",
        fields=["name", "parameter", "parameter_group"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Quality Inspection Parameter")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_quality_inspection_parameters(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Quality Inspection Parameter",
        fields=["name", "parameter", "parameter_group"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Quality Inspection Parameter")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_quality_inspection_parameter(name):
    try:
        if frappe.db.exists("Quality Inspection Parameter", name):
            doc = frappe.get_doc("Quality Inspection Parameter", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Quality Inspection Parameter {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quality Inspection Parameter Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_quality_inspection_parameter(**kwargs):
    try:
        doc = frappe.new_doc("Quality Inspection Parameter")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Quality Inspection Parameter created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quality Inspection Parameter Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_quality_inspection_parameter(name, **kwargs):
    try:
        if frappe.db.exists("Quality Inspection Parameter", name):
            doc = frappe.get_doc("Quality Inspection Parameter", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Quality Inspection Parameter updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Quality Inspection Parameter {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quality Inspection Parameter Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_quality_inspection_parameter(name):
    try:
        if frappe.db.exists("Quality Inspection Parameter", name):
            frappe.delete_doc("Quality Inspection Parameter", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Quality Inspection Parameter deleted successfully"}
        return {"status": "error", "message": f"Quality Inspection Parameter {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quality Inspection Parameter Deletion Error")
        return {"status": "error", "message": str(e)}, 500
