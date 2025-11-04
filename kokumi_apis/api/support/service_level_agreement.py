import frappe


@frappe.whitelist()
def service_level_agreement_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Service Level Agreement",
        fields=["name", "service_level", "entity"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Service Level Agreement")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_service_level_agreements(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Service Level Agreement",
        fields=["name", "service_level", "entity"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Service Level Agreement")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_service_level_agreement(name):
    try:
        if frappe.db.exists("Service Level Agreement", name):
            doc = frappe.get_doc("Service Level Agreement", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Service Level Agreement {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Service Level Agreement Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_service_level_agreement(**kwargs):
    try:
        doc = frappe.new_doc("Service Level Agreement")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Service Level Agreement created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Service Level Agreement Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_service_level_agreement(name, **kwargs):
    try:
        if frappe.db.exists("Service Level Agreement", name):
            doc = frappe.get_doc("Service Level Agreement", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Service Level Agreement updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Service Level Agreement {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Service Level Agreement Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_service_level_agreement(name):
    try:
        if frappe.db.exists("Service Level Agreement", name):
            frappe.delete_doc("Service Level Agreement", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Service Level Agreement deleted successfully"}
        return {"status": "error", "message": f"Service Level Agreement {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Service Level Agreement Deletion Error")
        return {"status": "error", "message": str(e)}, 500
