import frappe


@frappe.whitelist()
def bom_operation_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Operation",
        fields=["name", "operation", "description", "time_in_mins", "fixed_time"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("BOM Operation")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_operations(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Operation",
        fields=["name", "operation", "description", "time_in_mins", "fixed_time", "operating_cost", "workstation_type"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("BOM Operation")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_operation(name):
    try:
        if frappe.db.exists("BOM Operation", name):
            doc = frappe.get_doc("BOM Operation", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Operation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Operation Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_bom_operation(**kwargs):
    try:
        doc = frappe.new_doc("BOM Operation")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "BOM Operation created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Operation Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_bom_operation(name, **kwargs):
    try:
        if frappe.db.exists("BOM Operation", name):
            doc = frappe.get_doc("BOM Operation", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Operation updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Operation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Operation Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_bom_operation(name):
    try:
        if frappe.db.exists("BOM Operation", name):
            frappe.delete_doc("BOM Operation", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Operation deleted successfully"}
        return {"status": "error", "message": f"BOM Operation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Operation Deletion Error")
        return {"status": "error", "message": str(e)}, 500
