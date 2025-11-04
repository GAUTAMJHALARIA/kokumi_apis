import frappe


@frappe.whitelist()
def doctype_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "DocType",
        fields=["name", "module"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("DocType")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_doctypes(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "DocType",
        fields=["name", "module"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("DocType")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_doctype(name):
    try:
        if frappe.db.exists("DocType", name):
            doc = frappe.get_doc("DocType", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"DocType {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocType Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_doctype(**kwargs):
    try:
        doc = frappe.new_doc("DocType")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "DocType created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocType Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_doctype(name, **kwargs):
    try:
        if frappe.db.exists("DocType", name):
            doc = frappe.get_doc("DocType", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "DocType updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"DocType {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocType Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_doctype(name):
    try:
        if frappe.db.exists("DocType", name):
            frappe.delete_doc("DocType", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "DocType deleted successfully"}
        return {"status": "error", "message": f"DocType {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocType Deletion Error")
        return {"status": "error", "message": str(e)}, 500
