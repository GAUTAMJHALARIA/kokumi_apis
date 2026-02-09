import frappe


@frappe.whitelist()
def bom_update_log_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Update Log",
        fields=["name", "status", "update_type"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("BOM Update Log")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_update_logs(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Update Log",
        fields=["name", "status", "update_type", "new_bom", "current_bom", "error_log"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("BOM Update Log")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_update_log(name):
    try:
        if frappe.db.exists("BOM Update Log", name):
            doc = frappe.get_doc("BOM Update Log", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Update Log {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Update Log Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_bom_update_log(**kwargs):
    try:
        doc = frappe.new_doc("BOM Update Log")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "BOM Update Log created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Update Log Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_bom_update_log(name, **kwargs):
    try:
        if frappe.db.exists("BOM Update Log", name):
            doc = frappe.get_doc("BOM Update Log", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Update Log updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Update Log {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Update Log Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_bom_update_log(name):
    try:
        if frappe.db.exists("BOM Update Log", name):
            frappe.delete_doc("BOM Update Log", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Update Log deleted successfully"}
        return {"status": "error", "message": f"BOM Update Log {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Update Log Deletion Error")
        return {"status": "error", "message": str(e)}, 500
