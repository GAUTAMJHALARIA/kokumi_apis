import frappe


@frappe.whitelist()
def work_order_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Work Order Item",
        fields=["name", "item_code", "source_warehouse", "required_qty", "transferred_qty"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Work Order Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_work_order_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Work Order Item",
        fields=["name", "item_code", "source_warehouse", "required_qty", "transferred_qty", "consumed_qty", "returned_qty"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Work Order Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_work_order_item(name):
    try:
        if frappe.db.exists("Work Order Item", name):
            doc = frappe.get_doc("Work Order Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Work Order Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Work Order Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_work_order_item(**kwargs):
    try:
        doc = frappe.new_doc("Work Order Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Work Order Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Work Order Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_work_order_item(name, **kwargs):
    try:
        if frappe.db.exists("Work Order Item", name):
            doc = frappe.get_doc("Work Order Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Work Order Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Work Order Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Work Order Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_work_order_item(name):
    try:
        if frappe.db.exists("Work Order Item", name):
            frappe.delete_doc("Work Order Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Work Order Item deleted successfully"}
        return {"status": "error", "message": f"Work Order Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Work Order Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
