import frappe


@frappe.whitelist()
def bom_update_batch_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Update Batch",
        fields=["name", "status", "update_type"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("BOM Update Batch")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_update_batches(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Update Batch",
        fields=["name", "status", "update_type", "new_bom", "current_bom"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("BOM Update Batch")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_update_batch(name):
    try:
        if frappe.db.exists("BOM Update Batch", name):
            doc = frappe.get_doc("BOM Update Batch", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Update Batch {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Update Batch Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_bom_update_batch(**kwargs):
    try:
        doc = frappe.new_doc("BOM Update Batch")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "BOM Update Batch created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Update Batch Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_bom_update_batch(name, **kwargs):
    try:
        if frappe.db.exists("BOM Update Batch", name):
            doc = frappe.get_doc("BOM Update Batch", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Update Batch updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Update Batch {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Update Batch Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_bom_update_batch(name):
    try:
        if frappe.db.exists("BOM Update Batch", name):
            frappe.delete_doc("BOM Update Batch", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Update Batch deleted successfully"}
        return {"status": "error", "message": f"BOM Update Batch {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Update Batch Deletion Error")
        return {"status": "error", "message": str(e)}, 500
