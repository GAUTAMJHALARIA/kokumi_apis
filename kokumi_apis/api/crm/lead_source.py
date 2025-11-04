import frappe


@frappe.whitelist()
def lead_source_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Lead Source",
        fields=["name", "source_name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Lead Source")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_lead_sources(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Lead Source",
        fields=["name", "source_name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Lead Source")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_lead_source(name):
    try:
        if frappe.db.exists("Lead Source", name):
            doc = frappe.get_doc("Lead Source", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Lead Source {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Lead Source Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_lead_source(**kwargs):
    try:
        doc = frappe.new_doc("Lead Source")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Lead Source created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Lead Source Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_lead_source(name, **kwargs):
    try:
        if frappe.db.exists("Lead Source", name):
            doc = frappe.get_doc("Lead Source", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Lead Source updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Lead Source {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Lead Source Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_lead_source(name):
    try:
        if frappe.db.exists("Lead Source", name):
            frappe.delete_doc("Lead Source", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Lead Source deleted successfully"}
        return {"status": "error", "message": f"Lead Source {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Lead Source Deletion Error")
        return {"status": "error", "message": str(e)}, 500
