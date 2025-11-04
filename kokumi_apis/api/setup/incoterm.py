import frappe


@frappe.whitelist()
def incoterm_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Incoterm",
        fields=["name", "code", "title"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Incoterm")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_incoterms(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Incoterm",
        fields=["name", "code", "title"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Incoterm")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_incoterm(name):
    try:
        if frappe.db.exists("Incoterm", name):
            doc = frappe.get_doc("Incoterm", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Incoterm {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Incoterm Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_incoterm(**kwargs):
    try:
        doc = frappe.new_doc("Incoterm")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Incoterm created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Incoterm Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_incoterm(name, **kwargs):
    try:
        if frappe.db.exists("Incoterm", name):
            doc = frappe.get_doc("Incoterm", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Incoterm updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Incoterm {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Incoterm Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_incoterm(name):
    try:
        if frappe.db.exists("Incoterm", name):
            frappe.delete_doc("Incoterm", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Incoterm deleted successfully"}
        return {"status": "error", "message": f"Incoterm {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Incoterm Deletion Error")
        return {"status": "error", "message": str(e)}, 500
