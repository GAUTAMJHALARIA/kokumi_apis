import frappe


@frappe.whitelist()
def asset_repair_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Asset Repair",
        fields=["name", "downtime", "asset"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Asset Repair")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_asset_repairs(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Asset Repair",
        fields=["name", "downtime", "asset"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Asset Repair")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_asset_repair(name):
    try:
        if frappe.db.exists("Asset Repair", name):
            doc = frappe.get_doc("Asset Repair", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Asset Repair {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Asset Repair Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_asset_repair(**kwargs):
    try:
        doc = frappe.new_doc("Asset Repair")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Asset Repair created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Asset Repair Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_asset_repair(name, **kwargs):
    try:
        if frappe.db.exists("Asset Repair", name):
            doc = frappe.get_doc("Asset Repair", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Asset Repair updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Asset Repair {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Asset Repair Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_asset_repair(name):
    try:
        if frappe.db.exists("Asset Repair", name):
            frappe.delete_doc("Asset Repair", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Asset Repair deleted successfully"}
        return {"status": "error", "message": f"Asset Repair {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Asset Repair Deletion Error")
        return {"status": "error", "message": str(e)}, 500
