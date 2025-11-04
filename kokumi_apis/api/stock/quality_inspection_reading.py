import frappe


@frappe.whitelist()
def quality_inspection_reading_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Quality Inspection Reading",
        fields=["name", "specification", "reading_1", "status", "reading_value"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Quality Inspection Reading")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_quality_inspection_readings(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Quality Inspection Reading",
        fields=["name", "specification", "reading_1", "status", "reading_value", "numeric"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Quality Inspection Reading")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_quality_inspection_reading(name):
    try:
        if frappe.db.exists("Quality Inspection Reading", name):
            doc = frappe.get_doc("Quality Inspection Reading", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Quality Inspection Reading {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quality Inspection Reading Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_quality_inspection_reading(**kwargs):
    try:
        doc = frappe.new_doc("Quality Inspection Reading")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Quality Inspection Reading created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quality Inspection Reading Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_quality_inspection_reading(name, **kwargs):
    try:
        if frappe.db.exists("Quality Inspection Reading", name):
            doc = frappe.get_doc("Quality Inspection Reading", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Quality Inspection Reading updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Quality Inspection Reading {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quality Inspection Reading Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_quality_inspection_reading(name):
    try:
        if frappe.db.exists("Quality Inspection Reading", name):
            frappe.delete_doc("Quality Inspection Reading", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Quality Inspection Reading deleted successfully"}
        return {"status": "error", "message": f"Quality Inspection Reading {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quality Inspection Reading Deletion Error")
        return {"status": "error", "message": str(e)}, 500
