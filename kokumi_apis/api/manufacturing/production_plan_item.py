import frappe


@frappe.whitelist()
def production_plan_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Production Plan Item",
        fields=["name", "item_code", "bom_no", "planned_qty", "warehouse"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Production Plan Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_production_plan_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Production Plan Item",
        fields=["name", "item_code", "bom_no", "planned_qty", "warehouse", "planned_start_date", "stock_uom"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Production Plan Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_production_plan_item(name):
    try:
        if frappe.db.exists("Production Plan Item", name):
            doc = frappe.get_doc("Production Plan Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Production Plan Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Production Plan Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_production_plan_item(**kwargs):
    try:
        doc = frappe.new_doc("Production Plan Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Production Plan Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Production Plan Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_production_plan_item(name, **kwargs):
    try:
        if frappe.db.exists("Production Plan Item", name):
            doc = frappe.get_doc("Production Plan Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Production Plan Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Production Plan Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Production Plan Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_production_plan_item(name):
    try:
        if frappe.db.exists("Production Plan Item", name):
            frappe.delete_doc("Production Plan Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Production Plan Item deleted successfully"}
        return {"status": "error", "message": f"Production Plan Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Production Plan Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
