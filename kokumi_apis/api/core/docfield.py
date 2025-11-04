import frappe


@frappe.whitelist()
def docfield_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "DocField",
        fields=["name", "label", "fieldtype", "fieldname", "reqd"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("DocField")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_docfields(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "DocField",
        fields=["name", "label", "fieldtype", "fieldname", "reqd", "options", "description"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("DocField")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_docfield(name):
    try:
        if frappe.db.exists("DocField", name):
            doc = frappe.get_doc("DocField", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"DocField {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocField Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_docfield(**kwargs):
    try:
        doc = frappe.new_doc("DocField")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "DocField created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocField Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_docfield(name, **kwargs):
    try:
        if frappe.db.exists("DocField", name):
            doc = frappe.get_doc("DocField", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "DocField updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"DocField {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocField Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_docfield(name):
    try:
        if frappe.db.exists("DocField", name):
            frappe.delete_doc("DocField", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "DocField deleted successfully"}
        return {"status": "error", "message": f"DocField {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocField Deletion Error")
        return {"status": "error", "message": str(e)}, 500
