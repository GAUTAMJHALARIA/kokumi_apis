import frappe


@frappe.whitelist()
def quality_inspection_template_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Quality Inspection Template",
        fields=["name", "quality_inspection_template_name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Quality Inspection Template")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_quality_inspection_templates(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Quality Inspection Template",
        fields=["name", "quality_inspection_template_name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Quality Inspection Template")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_quality_inspection_template(name):
    try:
        if frappe.db.exists("Quality Inspection Template", name):
            doc = frappe.get_doc("Quality Inspection Template", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Quality Inspection Template {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quality Inspection Template Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_quality_inspection_template(**kwargs):
    try:
        doc = frappe.new_doc("Quality Inspection Template")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Quality Inspection Template created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quality Inspection Template Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_quality_inspection_template(name, **kwargs):
    try:
        if frappe.db.exists("Quality Inspection Template", name):
            doc = frappe.get_doc("Quality Inspection Template", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Quality Inspection Template updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Quality Inspection Template {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quality Inspection Template Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_quality_inspection_template(name):
    try:
        if frappe.db.exists("Quality Inspection Template", name):
            frappe.delete_doc("Quality Inspection Template", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Quality Inspection Template deleted successfully"}
        return {"status": "error", "message": f"Quality Inspection Template {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quality Inspection Template Deletion Error")
        return {"status": "error", "message": str(e)}, 500
