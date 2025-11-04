import frappe


@frappe.whitelist()
def branch_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Branch",
        fields=["name", "branch"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Branch")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_branches(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Branch",
        fields=["name", "branch"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Branch")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_branch(name):
    try:
        if frappe.db.exists("Branch", name):
            doc = frappe.get_doc("Branch", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Branch {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Branch Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_branch(**kwargs):
    try:
        doc = frappe.new_doc("Branch")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Branch created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Branch Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_branch(name, **kwargs):
    try:
        if frappe.db.exists("Branch", name):
            doc = frappe.get_doc("Branch", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Branch updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Branch {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Branch Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_branch(name):
    try:
        if frappe.db.exists("Branch", name):
            frappe.delete_doc("Branch", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Branch deleted successfully"}
        return {"status": "error", "message": f"Branch {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Branch Deletion Error")
        return {"status": "error", "message": str(e)}, 500
