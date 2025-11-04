import frappe


@frappe.whitelist()
def purchase_order_item_supplied_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Order Item Supplied",
        fields=["name", "main_item_code", "rm_item_code", "required_qty", "rate"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Purchase Order Item Supplied")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_purchase_order_item_supplieds(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Order Item Supplied",
        fields=["name", "main_item_code", "rm_item_code", "required_qty", "rate", "reserve_warehouse", "supplied_qty"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Purchase Order Item Supplied")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_purchase_order_item_supplied(name):
    try:
        if frappe.db.exists("Purchase Order Item Supplied", name):
            doc = frappe.get_doc("Purchase Order Item Supplied", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Purchase Order Item Supplied {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Order Item Supplied Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_purchase_order_item_supplied(**kwargs):
    try:
        doc = frappe.new_doc("Purchase Order Item Supplied")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Purchase Order Item Supplied created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Order Item Supplied Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_purchase_order_item_supplied(name, **kwargs):
    try:
        if frappe.db.exists("Purchase Order Item Supplied", name):
            doc = frappe.get_doc("Purchase Order Item Supplied", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Purchase Order Item Supplied updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Purchase Order Item Supplied {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Order Item Supplied Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_purchase_order_item_supplied(name):
    try:
        if frappe.db.exists("Purchase Order Item Supplied", name):
            frappe.delete_doc("Purchase Order Item Supplied", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Purchase Order Item Supplied deleted successfully"}
        return {"status": "error", "message": f"Purchase Order Item Supplied {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Order Item Supplied Deletion Error")
        return {"status": "error", "message": str(e)}, 500
