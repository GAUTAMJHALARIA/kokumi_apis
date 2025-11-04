import frappe


@frappe.whitelist()
def purchase_receipt_item_supplied_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Receipt Item Supplied",
        fields=["name", "main_item_code", "rm_item_code", "required_qty", "consumed_qty"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Purchase Receipt Item Supplied")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_purchase_receipt_item_supplieds(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Receipt Item Supplied",
        fields=["name", "main_item_code", "rm_item_code", "required_qty", "consumed_qty", "current_stock", "reference_name", "bom_detail_no"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Purchase Receipt Item Supplied")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_purchase_receipt_item_supplied(name):
    try:
        if frappe.db.exists("Purchase Receipt Item Supplied", name):
            doc = frappe.get_doc("Purchase Receipt Item Supplied", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Purchase Receipt Item Supplied {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Receipt Item Supplied Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_purchase_receipt_item_supplied(**kwargs):
    try:
        doc = frappe.new_doc("Purchase Receipt Item Supplied")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Purchase Receipt Item Supplied created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Receipt Item Supplied Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_purchase_receipt_item_supplied(name, **kwargs):
    try:
        if frappe.db.exists("Purchase Receipt Item Supplied", name):
            doc = frappe.get_doc("Purchase Receipt Item Supplied", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Purchase Receipt Item Supplied updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Purchase Receipt Item Supplied {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Receipt Item Supplied Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_purchase_receipt_item_supplied(name):
    try:
        if frappe.db.exists("Purchase Receipt Item Supplied", name):
            frappe.delete_doc("Purchase Receipt Item Supplied", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Purchase Receipt Item Supplied deleted successfully"}
        return {"status": "error", "message": f"Purchase Receipt Item Supplied {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Receipt Item Supplied Deletion Error")
        return {"status": "error", "message": str(e)}, 500
