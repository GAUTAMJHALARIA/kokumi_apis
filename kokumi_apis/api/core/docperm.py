import frappe


@frappe.whitelist()
def docperm_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "DocPerm",
        fields=["name", "role", "permlevel", "read", "write"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("DocPerm")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_docperms(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "DocPerm",
        fields=["name", "role", "permlevel", "read", "write", "create", "delete", "submit"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("DocPerm")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_docperm(name):
    try:
        if frappe.db.exists("DocPerm", name):
            doc = frappe.get_doc("DocPerm", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"DocPerm {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocPerm Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_docperm(**kwargs):
    try:
        doc = frappe.new_doc("DocPerm")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "DocPerm created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocPerm Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_docperm(name, **kwargs):
    try:
        if frappe.db.exists("DocPerm", name):
            doc = frappe.get_doc("DocPerm", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "DocPerm updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"DocPerm {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocPerm Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_docperm(name):
    try:
        if frappe.db.exists("DocPerm", name):
            frappe.delete_doc("DocPerm", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "DocPerm deleted successfully"}
        return {"status": "error", "message": f"DocPerm {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocPerm Deletion Error")
        return {"status": "error", "message": str(e)}, 500
