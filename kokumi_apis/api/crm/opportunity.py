import frappe


@frappe.whitelist()
def opportunity_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Opportunity",
        fields=["name", "naming_series", "opportunity_from", "opportunity_type", "status"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Opportunity")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_opportunities(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Opportunity",
        fields=["name", "naming_series", "opportunity_from", "opportunity_type", "status"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Opportunity")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_opportunity(name):
    try:
        if frappe.db.exists("Opportunity", name):
            doc = frappe.get_doc("Opportunity", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Opportunity {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Opportunity Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_opportunity(**kwargs):
    try:
        doc = frappe.new_doc("Opportunity")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Opportunity created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Opportunity Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_opportunity(name, **kwargs):
    try:
        if frappe.db.exists("Opportunity", name):
            doc = frappe.get_doc("Opportunity", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Opportunity updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Opportunity {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Opportunity Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_opportunity(name):
    try:
        if frappe.db.exists("Opportunity", name):
            frappe.delete_doc("Opportunity", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Opportunity deleted successfully"}
        return {"status": "error", "message": f"Opportunity {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Opportunity Deletion Error")
        return {"status": "error", "message": str(e)}, 500
