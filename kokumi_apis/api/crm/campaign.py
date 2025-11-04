import frappe


@frappe.whitelist()
def campaign_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Campaign",
        fields=["name", "description"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Campaign")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_campaigns(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Campaign",
        fields=["name", "description"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Campaign")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_campaign(name):
    try:
        if frappe.db.exists("Campaign", name):
            doc = frappe.get_doc("Campaign", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Campaign {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Campaign Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_campaign(**kwargs):
    try:
        doc = frappe.new_doc("Campaign")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Campaign created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Campaign Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_campaign(name, **kwargs):
    try:
        if frappe.db.exists("Campaign", name):
            doc = frappe.get_doc("Campaign", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Campaign updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Campaign {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Campaign Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_campaign(name):
    try:
        if frappe.db.exists("Campaign", name):
            frappe.delete_doc("Campaign", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Campaign deleted successfully"}
        return {"status": "error", "message": f"Campaign {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Campaign Deletion Error")
        return {"status": "error", "message": str(e)}, 500
