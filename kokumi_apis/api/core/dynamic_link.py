import frappe


@frappe.whitelist()
def dynamic_link_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Dynamic Link",
        fields=["name", "link_doctype", "link_name", "link_title"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Dynamic Link")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_dynamic_links(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Dynamic Link",
        fields=["name", "link_doctype", "link_name", "link_title"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Dynamic Link")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_dynamic_link(name):
    try:
        if frappe.db.exists("Dynamic Link", name):
            doc = frappe.get_doc("Dynamic Link", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Dynamic Link {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dynamic Link Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_dynamic_link(**kwargs):
    try:
        doc = frappe.new_doc("Dynamic Link")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Dynamic Link created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dynamic Link Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_dynamic_link(name, **kwargs):
    try:
        if frappe.db.exists("Dynamic Link", name):
            doc = frappe.get_doc("Dynamic Link", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Dynamic Link updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Dynamic Link {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dynamic Link Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_dynamic_link(name):
    try:
        if frappe.db.exists("Dynamic Link", name):
            frappe.delete_doc("Dynamic Link", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Dynamic Link deleted successfully"}
        return {"status": "error", "message": f"Dynamic Link {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dynamic Link Deletion Error")
        return {"status": "error", "message": str(e)}, 500
