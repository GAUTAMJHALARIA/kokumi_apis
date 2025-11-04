import frappe


@frappe.whitelist()
def opportunity_type_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Opportunity Type",
        fields=["name", "description"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Opportunity Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_opportunity_types(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Opportunity Type",
        fields=["name", "description"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Opportunity Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_opportunity_type(name):
    try:
        if frappe.db.exists("Opportunity Type", name):
            doc = frappe.get_doc("Opportunity Type", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Opportunity Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Opportunity Type Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_opportunity_type(**kwargs):
    try:
        doc = frappe.new_doc("Opportunity Type")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Opportunity Type created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Opportunity Type Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_opportunity_type(name, **kwargs):
    try:
        if frappe.db.exists("Opportunity Type", name):
            doc = frappe.get_doc("Opportunity Type", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Opportunity Type updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Opportunity Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Opportunity Type Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_opportunity_type(name):
    try:
        if frappe.db.exists("Opportunity Type", name):
            frappe.delete_doc("Opportunity Type", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Opportunity Type deleted successfully"}
        return {"status": "error", "message": f"Opportunity Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Opportunity Type Deletion Error")
        return {"status": "error", "message": str(e)}, 500
