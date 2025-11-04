import frappe


@frappe.whitelist()
def prospect_lead_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Prospect Lead",
        fields=["name", "lead", "lead_name", "status", "email"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Prospect Lead")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_prospect_leads(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Prospect Lead",
        fields=["name", "lead", "lead_name", "status", "email", "mobile_no", "lead_owner"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Prospect Lead")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_prospect_lead(name):
    try:
        if frappe.db.exists("Prospect Lead", name):
            doc = frappe.get_doc("Prospect Lead", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Prospect Lead {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Prospect Lead Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_prospect_lead(**kwargs):
    try:
        doc = frappe.new_doc("Prospect Lead")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Prospect Lead created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Prospect Lead Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_prospect_lead(name, **kwargs):
    try:
        if frappe.db.exists("Prospect Lead", name):
            doc = frappe.get_doc("Prospect Lead", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Prospect Lead updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Prospect Lead {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Prospect Lead Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_prospect_lead(name):
    try:
        if frappe.db.exists("Prospect Lead", name):
            frappe.delete_doc("Prospect Lead", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Prospect Lead deleted successfully"}
        return {"status": "error", "message": f"Prospect Lead {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Prospect Lead Deletion Error")
        return {"status": "error", "message": str(e)}, 500
