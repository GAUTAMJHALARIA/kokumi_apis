import frappe


@frappe.whitelist()
def job_card_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Job Card Item",
        fields=["name", "item_code", "source_warehouse", "required_qty"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Job Card Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_job_card_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Job Card Item",
        fields=["name", "item_code", "source_warehouse", "required_qty"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Job Card Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_job_card_item(name):
    try:
        if frappe.db.exists("Job Card Item", name):
            doc = frappe.get_doc("Job Card Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Job Card Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Job Card Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_job_card_item(**kwargs):
    try:
        doc = frappe.new_doc("Job Card Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Job Card Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Job Card Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_job_card_item(name, **kwargs):
    try:
        if frappe.db.exists("Job Card Item", name):
            doc = frappe.get_doc("Job Card Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Job Card Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Job Card Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Job Card Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_job_card_item(name):
    try:
        if frappe.db.exists("Job Card Item", name):
            frappe.delete_doc("Job Card Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Job Card Item deleted successfully"}
        return {"status": "error", "message": f"Job Card Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Job Card Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
