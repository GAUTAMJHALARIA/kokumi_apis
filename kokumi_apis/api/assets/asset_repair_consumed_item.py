import frappe


@frappe.whitelist()
def asset_repair_consumed_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Asset Repair Consumed Item",
        fields=["name", "valuation_rate", "consumed_quantity", "total_value", "item_code"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Asset Repair Consumed Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_asset_repair_consumed_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Asset Repair Consumed Item",
        fields=["name", "valuation_rate", "consumed_quantity", "total_value", "item_code", "warehouse"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Asset Repair Consumed Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_asset_repair_consumed_item(name):
    try:
        if frappe.db.exists("Asset Repair Consumed Item", name):
            doc = frappe.get_doc("Asset Repair Consumed Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Asset Repair Consumed Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Asset Repair Consumed Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_asset_repair_consumed_item(**kwargs):
    try:
        doc = frappe.new_doc("Asset Repair Consumed Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Asset Repair Consumed Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Asset Repair Consumed Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_asset_repair_consumed_item(name, **kwargs):
    try:
        if frappe.db.exists("Asset Repair Consumed Item", name):
            doc = frappe.get_doc("Asset Repair Consumed Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Asset Repair Consumed Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Asset Repair Consumed Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Asset Repair Consumed Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_asset_repair_consumed_item(name):
    try:
        if frappe.db.exists("Asset Repair Consumed Item", name):
            frappe.delete_doc("Asset Repair Consumed Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Asset Repair Consumed Item deleted successfully"}
        return {"status": "error", "message": f"Asset Repair Consumed Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Asset Repair Consumed Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
