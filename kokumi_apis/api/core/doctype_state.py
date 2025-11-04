import frappe


@frappe.whitelist()
def doctype_state_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "DocType State",
        fields=["name", "title", "color"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("DocType State")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_doctype_states(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "DocType State",
        fields=["name", "title", "color"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("DocType State")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_doctype_state(name):
    try:
        if frappe.db.exists("DocType State", name):
            doc = frappe.get_doc("DocType State", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"DocType State {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocType State Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_doctype_state(**kwargs):
    try:
        doc = frappe.new_doc("DocType State")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "DocType State created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocType State Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_doctype_state(name, **kwargs):
    try:
        if frappe.db.exists("DocType State", name):
            doc = frappe.get_doc("DocType State", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "DocType State updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"DocType State {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocType State Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_doctype_state(name):
    try:
        if frappe.db.exists("DocType State", name):
            frappe.delete_doc("DocType State", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "DocType State deleted successfully"}
        return {"status": "error", "message": f"DocType State {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "DocType State Deletion Error")
        return {"status": "error", "message": str(e)}, 500
