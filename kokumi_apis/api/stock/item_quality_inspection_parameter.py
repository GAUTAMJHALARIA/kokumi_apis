import frappe


@frappe.whitelist()
def item_quality_inspection_parameter_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item Quality Inspection Parameter",
        fields=["name", "specification", "value", "min_value", "max_value"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Item Quality Inspection Parameter")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_item_quality_inspection_parameters(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item Quality Inspection Parameter",
        fields=["name", "specification", "value", "min_value", "max_value", "numeric"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Item Quality Inspection Parameter")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_item_quality_inspection_parameter(name):
    try:
        if frappe.db.exists("Item Quality Inspection Parameter", name):
            doc = frappe.get_doc("Item Quality Inspection Parameter", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Item Quality Inspection Parameter {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Quality Inspection Parameter Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_item_quality_inspection_parameter(**kwargs):
    try:
        doc = frappe.new_doc("Item Quality Inspection Parameter")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Item Quality Inspection Parameter created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Quality Inspection Parameter Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_item_quality_inspection_parameter(name, **kwargs):
    try:
        if frappe.db.exists("Item Quality Inspection Parameter", name):
            doc = frappe.get_doc("Item Quality Inspection Parameter", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Item Quality Inspection Parameter updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Item Quality Inspection Parameter {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Quality Inspection Parameter Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_item_quality_inspection_parameter(name):
    try:
        if frappe.db.exists("Item Quality Inspection Parameter", name):
            frappe.delete_doc("Item Quality Inspection Parameter", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Item Quality Inspection Parameter deleted successfully"}
        return {"status": "error", "message": f"Item Quality Inspection Parameter {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Quality Inspection Parameter Deletion Error")
        return {"status": "error", "message": str(e)}, 500
