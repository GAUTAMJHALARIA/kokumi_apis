import frappe


@frappe.whitelist()
def serial_no_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Serial No",
        fields=["name", "item_code", "company", "warehouse", "status"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Serial No")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_serial_nos(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Serial No",
        fields=["name", "item_code", "company", "warehouse", "status"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Serial No")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_serial_no(name):
    try:
        if frappe.db.exists("Serial No", name):
            doc = frappe.get_doc("Serial No", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Serial No {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Serial No Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_serial_no(**kwargs):
    try:
        doc = frappe.new_doc("Serial No")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Serial No created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Serial No Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_serial_no(name, **kwargs):
    try:
        if frappe.db.exists("Serial No", name):
            doc = frappe.get_doc("Serial No", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Serial No updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Serial No {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Serial No Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_serial_no(name):
    try:
        if frappe.db.exists("Serial No", name):
            frappe.delete_doc("Serial No", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Serial No deleted successfully"}
        return {"status": "error", "message": f"Serial No {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Serial No Deletion Error")
        return {"status": "error", "message": str(e)}, 500
