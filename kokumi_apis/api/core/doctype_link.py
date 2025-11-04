import frappe


@frappe.whitelist()
def doctype_link_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "DocType Link",
        fields=["name", "link_doctype", "link_fieldname", "group"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("DocType Link")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_doctype_links(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "DocType Link",
        fields=["name", "link_doctype", "link_fieldname", "group"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("DocType Link")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_doctype_link(name):
    try:
        if frappe.db.exists("DocType Link", name):
            doc = frappe.get_doc("DocType Link", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"DocType Link {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocType Link Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_doctype_link(**kwargs):
    try:
        doc = frappe.new_doc("DocType Link")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "DocType Link created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocType Link Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_doctype_link(name, **kwargs):
    try:
        if frappe.db.exists("DocType Link", name):
            doc = frappe.get_doc("DocType Link", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "DocType Link updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"DocType Link {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocType Link Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_doctype_link(name):
    try:
        if frappe.db.exists("DocType Link", name):
            frappe.delete_doc("DocType Link", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "DocType Link deleted successfully"}
        return {"status": "error", "message": f"DocType Link {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocType Link Deletion Error")
        return {"status": "error", "message": str(e)}, 500
