import frappe


@frappe.whitelist()
def product_bundle_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Product Bundle Item",
        fields=["name", "item_code", "qty", "description", "uom"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Product Bundle Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_product_bundle_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Product Bundle Item",
        fields=["name", "item_code", "qty", "description", "uom"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Product Bundle Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_product_bundle_item(name):
    try:
        if frappe.db.exists("Product Bundle Item", name):
            doc = frappe.get_doc("Product Bundle Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Product Bundle Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Product Bundle Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_product_bundle_item(**kwargs):
    try:
        doc = frappe.new_doc("Product Bundle Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Product Bundle Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Product Bundle Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_product_bundle_item(name, **kwargs):
    try:
        if frappe.db.exists("Product Bundle Item", name):
            doc = frappe.get_doc("Product Bundle Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Product Bundle Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Product Bundle Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Product Bundle Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_product_bundle_item(name):
    try:
        if frappe.db.exists("Product Bundle Item", name):
            frappe.delete_doc("Product Bundle Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Product Bundle Item deleted successfully"}
        return {"status": "error", "message": f"Product Bundle Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Product Bundle Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
