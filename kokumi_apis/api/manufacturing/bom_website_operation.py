import frappe


@frappe.whitelist()
def bom_website_operation_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Website Operation",
        fields=["name", "operation", "workstation"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("BOM Website Operation")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_website_operations(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Website Operation",
        fields=["name", "operation", "workstation", "time_in_mins", "parent"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("BOM Website Operation")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bom_website_operation(name):
    try:
        if frappe.db.exists("BOM Website Operation", name):
            doc = frappe.get_doc("BOM Website Operation", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Website Operation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Website Operation Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_bom_website_operation(**kwargs):
    try:
        doc = frappe.new_doc("BOM Website Operation")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "BOM Website Operation created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Website Operation Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_bom_website_operation(name, **kwargs):
    try:
        if frappe.db.exists("BOM Website Operation", name):
            doc = frappe.get_doc("BOM Website Operation", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Website Operation updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"BOM Website Operation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Website Operation Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_bom_website_operation(name):
    try:
        if frappe.db.exists("BOM Website Operation", name):
            frappe.delete_doc("BOM Website Operation", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "BOM Website Operation deleted successfully"}
        return {"status": "error", "message": f"BOM Website Operation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Website Operation Deletion Error")
        return {"status": "error", "message": str(e)}, 500
