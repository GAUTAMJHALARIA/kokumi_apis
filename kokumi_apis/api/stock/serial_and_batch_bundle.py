import frappe


@frappe.whitelist()
def serial_and_batch_bundle_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Serial and Batch Bundle",
        fields=["name", "company", "item_code", "voucher_type", "warehouse"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Serial and Batch Bundle")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_serial_and_batch_bundles(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Serial and Batch Bundle",
        fields=["name", "company", "item_code", "voucher_type", "warehouse"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Serial and Batch Bundle")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_serial_and_batch_bundle(name):
    try:
        if frappe.db.exists("Serial and Batch Bundle", name):
            doc = frappe.get_doc("Serial and Batch Bundle", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Serial and Batch Bundle {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Serial and Batch Bundle Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_serial_and_batch_bundle(**kwargs):
    try:
        doc = frappe.new_doc("Serial and Batch Bundle")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Serial and Batch Bundle created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Serial and Batch Bundle Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_serial_and_batch_bundle(name, **kwargs):
    try:
        if frappe.db.exists("Serial and Batch Bundle", name):
            doc = frappe.get_doc("Serial and Batch Bundle", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Serial and Batch Bundle updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Serial and Batch Bundle {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Serial and Batch Bundle Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_serial_and_batch_bundle(name):
    try:
        if frappe.db.exists("Serial and Batch Bundle", name):
            frappe.delete_doc("Serial and Batch Bundle", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Serial and Batch Bundle deleted successfully"}
        return {"status": "error", "message": f"Serial and Batch Bundle {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Serial and Batch Bundle Deletion Error")
        return {"status": "error", "message": str(e)}, 500
