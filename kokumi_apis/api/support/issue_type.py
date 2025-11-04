import frappe


@frappe.whitelist()
def issue_type_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Issue Type",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Issue Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_issue_types(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Issue Type",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Issue Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_issue_type(name):
    try:
        if frappe.db.exists("Issue Type", name):
            doc = frappe.get_doc("Issue Type", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Issue Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Issue Type Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_issue_type(**kwargs):
    try:
        doc = frappe.new_doc("Issue Type")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Issue Type created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Issue Type Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_issue_type(name, **kwargs):
    try:
        if frappe.db.exists("Issue Type", name):
            doc = frappe.get_doc("Issue Type", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Issue Type updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Issue Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Issue Type Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_issue_type(name):
    try:
        if frappe.db.exists("Issue Type", name):
            frappe.delete_doc("Issue Type", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Issue Type deleted successfully"}
        return {"status": "error", "message": f"Issue Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Issue Type Deletion Error")
        return {"status": "error", "message": str(e)}, 500
