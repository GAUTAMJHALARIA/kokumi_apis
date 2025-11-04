import frappe


@frappe.whitelist()
def issue_priority_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Issue Priority",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Issue Priority")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_issue_priorities(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Issue Priority",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Issue Priority")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_issue_priority(name):
    try:
        if frappe.db.exists("Issue Priority", name):
            doc = frappe.get_doc("Issue Priority", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Issue Priority {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Issue Priority Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_issue_priority(**kwargs):
    try:
        doc = frappe.new_doc("Issue Priority")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Issue Priority created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Issue Priority Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_issue_priority(name, **kwargs):
    try:
        if frappe.db.exists("Issue Priority", name):
            doc = frappe.get_doc("Issue Priority", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Issue Priority updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Issue Priority {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Issue Priority Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_issue_priority(name):
    try:
        if frappe.db.exists("Issue Priority", name):
            frappe.delete_doc("Issue Priority", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Issue Priority deleted successfully"}
        return {"status": "error", "message": f"Issue Priority {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Issue Priority Deletion Error")
        return {"status": "error", "message": str(e)}, 500
