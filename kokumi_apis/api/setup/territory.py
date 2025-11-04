import frappe


@frappe.whitelist()
def territory_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Territory",
        fields=["name", "territory_name", "parent_territory", "is_group", "territory_manager"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Territory")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_territories(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Territory",
        fields=["name", "territory_name", "parent_territory", "is_group", "territory_manager"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Territory")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_territory(name):
    try:
        if frappe.db.exists("Territory", name):
            doc = frappe.get_doc("Territory", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Territory {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Territory Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_territory(**kwargs):
    try:
        doc = frappe.new_doc("Territory")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Territory created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Territory Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_territory(name, **kwargs):
    try:
        if frappe.db.exists("Territory", name):
            doc = frappe.get_doc("Territory", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Territory updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Territory {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Territory Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_territory(name):
    try:
        if frappe.db.exists("Territory", name):
            frappe.delete_doc("Territory", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Territory deleted successfully"}
        return {"status": "error", "message": f"Territory {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Territory Deletion Error")
        return {"status": "error", "message": str(e)}, 500
