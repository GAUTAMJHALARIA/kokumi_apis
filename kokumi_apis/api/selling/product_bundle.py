import frappe


@frappe.whitelist()
def product_bundle_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Product Bundle",
        fields=["name", "new_item_code", "description"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Product Bundle")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_product_bundles(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Product Bundle",
        fields=["name", "new_item_code", "description"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Product Bundle")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_product_bundle(name):
    try:
        if frappe.db.exists("Product Bundle", name):
            doc = frappe.get_doc("Product Bundle", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Product Bundle {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Product Bundle Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_product_bundle(**kwargs):
    try:
        doc = frappe.new_doc("Product Bundle")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Product Bundle created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Product Bundle Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_product_bundle(name, **kwargs):
    try:
        if frappe.db.exists("Product Bundle", name):
            doc = frappe.get_doc("Product Bundle", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Product Bundle updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Product Bundle {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Product Bundle Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_product_bundle(name):
    try:
        if frappe.db.exists("Product Bundle", name):
            frappe.delete_doc("Product Bundle", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Product Bundle deleted successfully"}
        return {"status": "error", "message": f"Product Bundle {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Product Bundle Deletion Error")
        return {"status": "error", "message": str(e)}, 500
