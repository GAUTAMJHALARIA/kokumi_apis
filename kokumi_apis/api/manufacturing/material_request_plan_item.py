import frappe


@frappe.whitelist()
def material_request_plan_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Material Request Plan Item",
        fields=["name", "item_code", "warehouse", "material_request_type", "quantity"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Material Request Plan Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_material_request_plan_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Material Request Plan Item",
        fields=["name", "item_code", "warehouse", "material_request_type", "quantity", "actual_qty", "min_order_qty", "required_bom_qty"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Material Request Plan Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_material_request_plan_item(name):
    try:
        if frappe.db.exists("Material Request Plan Item", name):
            doc = frappe.get_doc("Material Request Plan Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Material Request Plan Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Material Request Plan Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_material_request_plan_item(**kwargs):
    try:
        doc = frappe.new_doc("Material Request Plan Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Material Request Plan Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Material Request Plan Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_material_request_plan_item(name, **kwargs):
    try:
        if frappe.db.exists("Material Request Plan Item", name):
            doc = frappe.get_doc("Material Request Plan Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Material Request Plan Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Material Request Plan Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Material Request Plan Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_material_request_plan_item(name):
    try:
        if frappe.db.exists("Material Request Plan Item", name):
            frappe.delete_doc("Material Request Plan Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Material Request Plan Item deleted successfully"}
        return {"status": "error", "message": f"Material Request Plan Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Material Request Plan Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
