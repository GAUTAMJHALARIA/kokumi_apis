import frappe


@frappe.whitelist()
def batch_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Batch",
        fields=["name", "item"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Batch")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_batches(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Batch",
        fields=[
            "name",
            "item",
            "manufacturing_date",
            "expiry_date",
        ],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Batch")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def create_batch(**kwargs):
    try:
        doc = frappe.new_doc("Batch")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {
            "status": "success",
            "message": "Batch created successfully",
            "data": doc.as_dict(),
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Batch Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def get_batch(name):
    try:
        if frappe.db.exists("Batch", name):
            doc = frappe.get_doc("Batch", name)
            return {"status": "success", "data": doc.as_dict()}
        else:
            return {"status": "error", "message": f"Batch {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Batch Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_batch(name, **kwargs):
    try:
        if frappe.db.exists("Batch", name):
            doc = frappe.get_doc("Batch", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Batch updated successfully",
                "data": doc.as_dict(),
            }
        else:
            return {"status": "error", "message": f"Batch {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Batch Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_batch(name):
    try:
        if frappe.db.exists("Batch", name):
            frappe.delete_doc("Batch", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Batch deleted successfully"}
        else:
            return {"status": "error", "message": f"Batch {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Batch Deletion Error")
        return {"status": "error", "message": str(e)}, 500
