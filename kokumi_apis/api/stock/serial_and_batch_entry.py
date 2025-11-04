import frappe


@frappe.whitelist()
def serial_and_batch_entry_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Serial and Batch Entry",
        fields=["name", "serial_no", "batch_no", "qty", "warehouse"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Serial and Batch Entry")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_serial_and_batch_entries(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Serial and Batch Entry",
        fields=["name", "serial_no", "batch_no", "qty", "warehouse"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Serial and Batch Entry")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_serial_and_batch_entry(name):
    try:
        if frappe.db.exists("Serial and Batch Entry", name):
            doc = frappe.get_doc("Serial and Batch Entry", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Serial and Batch Entry {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Serial and Batch Entry Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_serial_and_batch_entry(**kwargs):
    try:
        doc = frappe.new_doc("Serial and Batch Entry")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Serial and Batch Entry created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Serial and Batch Entry Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_serial_and_batch_entry(name, **kwargs):
    try:
        if frappe.db.exists("Serial and Batch Entry", name):
            doc = frappe.get_doc("Serial and Batch Entry", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Serial and Batch Entry updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Serial and Batch Entry {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Serial and Batch Entry Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_serial_and_batch_entry(name):
    try:
        if frappe.db.exists("Serial and Batch Entry", name):
            frappe.delete_doc("Serial and Batch Entry", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Serial and Batch Entry deleted successfully"}
        return {"status": "error", "message": f"Serial and Batch Entry {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Serial and Batch Entry Deletion Error")
        return {"status": "error", "message": str(e)}, 500
