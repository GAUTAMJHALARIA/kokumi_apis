import frappe


@frappe.whitelist()
def prospect_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Prospect",
        fields=["name", "industry", "territory", "annual_revenue"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Prospect")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_prospects(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Prospect",
        fields=["name", "industry", "territory", "annual_revenue"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Prospect")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_prospect(name):
    try:
        if frappe.db.exists("Prospect", name):
            doc = frappe.get_doc("Prospect", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Prospect {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Prospect Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_prospect(**kwargs):
    try:
        doc = frappe.new_doc("Prospect")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Prospect created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Prospect Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_prospect(name, **kwargs):
    try:
        if frappe.db.exists("Prospect", name):
            doc = frappe.get_doc("Prospect", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Prospect updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Prospect {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Prospect Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_prospect(name):
    try:
        if frappe.db.exists("Prospect", name):
            frappe.delete_doc("Prospect", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Prospect deleted successfully"}
        return {"status": "error", "message": f"Prospect {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Prospect Deletion Error")
        return {"status": "error", "message": str(e)}, 500
