import frappe


@frappe.whitelist()
def doctype_action_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "DocType Action",
        fields=["name", "label", "group", "action_type", "action"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("DocType Action")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_doctype_actions(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "DocType Action",
        fields=["name", "label", "group", "action_type", "action"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("DocType Action")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_doctype_action(name):
    try:
        if frappe.db.exists("DocType Action", name):
            doc = frappe.get_doc("DocType Action", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"DocType Action {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocType Action Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_doctype_action(**kwargs):
    try:
        doc = frappe.new_doc("DocType Action")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "DocType Action created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocType Action Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_doctype_action(name, **kwargs):
    try:
        if frappe.db.exists("DocType Action", name):
            doc = frappe.get_doc("DocType Action", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "DocType Action updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"DocType Action {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocType Action Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_doctype_action(name):
    try:
        if frappe.db.exists("DocType Action", name):
            frappe.delete_doc("DocType Action", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "DocType Action deleted successfully"}
        return {"status": "error", "message": f"DocType Action {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocType Action Deletion Error")
        return {"status": "error", "message": str(e)}, 500
