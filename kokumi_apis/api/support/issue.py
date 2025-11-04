import frappe


@frappe.whitelist()
def issue_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Issue",
        fields=["name", "raised_by", "status", "priority"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Issue")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_issues(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Issue",
        fields=["name", "raised_by", "status", "priority"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Issue")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_issue(name):
    try:
        if frappe.db.exists("Issue", name):
            doc = frappe.get_doc("Issue", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Issue {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Issue Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_issue(**kwargs):
    try:
        doc = frappe.new_doc("Issue")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Issue created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Issue Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_issue(name, **kwargs):
    try:
        if frappe.db.exists("Issue", name):
            doc = frappe.get_doc("Issue", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Issue updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Issue {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Issue Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_issue(name):
    try:
        if frappe.db.exists("Issue", name):
            frappe.delete_doc("Issue", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Issue deleted successfully"}
        return {"status": "error", "message": f"Issue {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Issue Deletion Error")
        return {"status": "error", "message": str(e)}, 500
