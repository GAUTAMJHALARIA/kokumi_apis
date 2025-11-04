import frappe


@frappe.whitelist()
def material_request_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Material Request Item",
        fields=["name", "item_code", "qty", "uom", "warehouse"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Material Request Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_material_request_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Material Request Item",
        fields=["name", "item_code", "qty", "uom", "warehouse", "schedule_date"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Material Request Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_material_request_item(name):
    try:
        if frappe.db.exists("Material Request Item", name):
            doc = frappe.get_doc("Material Request Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Material Request Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Material Request Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_material_request_item(**kwargs):
    try:
        doc = frappe.new_doc("Material Request Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Material Request Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Material Request Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_material_request_item(name, **kwargs):
    try:
        if frappe.db.exists("Material Request Item", name):
            doc = frappe.get_doc("Material Request Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Material Request Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Material Request Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Material Request Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_material_request_item(name):
    try:
        if frappe.db.exists("Material Request Item", name):
            frappe.delete_doc("Material Request Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Material Request Item deleted successfully"}
        return {"status": "error", "message": f"Material Request Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Material Request Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
