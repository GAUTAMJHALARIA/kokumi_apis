import frappe


@frappe.whitelist()
def lead_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Lead",
        fields=["name", "company_name", "status", "territory", "job_title"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Lead")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_leads(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Lead",
        fields=["name", "company_name", "status", "territory", "job_title"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Lead")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_lead(name):
    try:
        if frappe.db.exists("Lead", name):
            doc = frappe.get_doc("Lead", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Lead {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Lead Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_lead(**kwargs):
    try:
        doc = frappe.new_doc("Lead")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Lead created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Lead Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_lead(name, **kwargs):
    try:
        if frappe.db.exists("Lead", name):
            doc = frappe.get_doc("Lead", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Lead updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Lead {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Lead Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_lead(name):
    try:
        if frappe.db.exists("Lead", name):
            frappe.delete_doc("Lead", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Lead deleted successfully"}
        return {"status": "error", "message": f"Lead {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Lead Deletion Error")
        return {"status": "error", "message": str(e)}, 500
