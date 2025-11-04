import frappe


@frappe.whitelist()
def prospect_opportunity_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Prospect Opportunity",
        fields=["name", "opportunity", "amount", "stage", "probability"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Prospect Opportunity")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_prospect_opportunities(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Prospect Opportunity",
        fields=["name", "opportunity", "amount", "stage", "probability", "expected_closing", "deal_owner"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Prospect Opportunity")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_prospect_opportunity(name):
    try:
        if frappe.db.exists("Prospect Opportunity", name):
            doc = frappe.get_doc("Prospect Opportunity", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Prospect Opportunity {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Prospect Opportunity Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_prospect_opportunity(**kwargs):
    try:
        doc = frappe.new_doc("Prospect Opportunity")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Prospect Opportunity created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Prospect Opportunity Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_prospect_opportunity(name, **kwargs):
    try:
        if frappe.db.exists("Prospect Opportunity", name):
            doc = frappe.get_doc("Prospect Opportunity", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Prospect Opportunity updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Prospect Opportunity {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Prospect Opportunity Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_prospect_opportunity(name):
    try:
        if frappe.db.exists("Prospect Opportunity", name):
            frappe.delete_doc("Prospect Opportunity", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Prospect Opportunity deleted successfully"}
        return {"status": "error", "message": f"Prospect Opportunity {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Prospect Opportunity Deletion Error")
        return {"status": "error", "message": str(e)}, 500
