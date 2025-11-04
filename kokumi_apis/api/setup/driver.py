import frappe


@frappe.whitelist()
def driver_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Driver",
        fields=["name", "full_name", "status", "employee"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Driver")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_drivers(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Driver",
        fields=["name", "full_name", "status", "employee"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Driver")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_driver(name):
    try:
        if frappe.db.exists("Driver", name):
            doc = frappe.get_doc("Driver", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Driver {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Driver Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_driver(**kwargs):
    try:
        doc = frappe.new_doc("Driver")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Driver created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Driver Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_driver(name, **kwargs):
    try:
        if frappe.db.exists("Driver", name):
            doc = frappe.get_doc("Driver", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Driver updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Driver {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Driver Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_driver(name):
    try:
        if frappe.db.exists("Driver", name):
            frappe.delete_doc("Driver", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Driver deleted successfully"}
        return {"status": "error", "message": f"Driver {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Driver Deletion Error")
        return {"status": "error", "message": str(e)}, 500
