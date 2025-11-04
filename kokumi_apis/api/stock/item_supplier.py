import frappe


@frappe.whitelist()
def item_supplier_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item Supplier",
        fields=["name", "supplier", "supplier_part_no"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Item Supplier")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_item_suppliers(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item Supplier",
        fields=["name", "supplier", "supplier_part_no"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Item Supplier")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_item_supplier(name):
    try:
        if frappe.db.exists("Item Supplier", name):
            doc = frappe.get_doc("Item Supplier", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Item Supplier {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Supplier Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_item_supplier(**kwargs):
    try:
        doc = frappe.new_doc("Item Supplier")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Item Supplier created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Supplier Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_item_supplier(name, **kwargs):
    try:
        if frappe.db.exists("Item Supplier", name):
            doc = frappe.get_doc("Item Supplier", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Item Supplier updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Item Supplier {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Supplier Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_item_supplier(name):
    try:
        if frappe.db.exists("Item Supplier", name):
            frappe.delete_doc("Item Supplier", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Item Supplier deleted successfully"}
        return {"status": "error", "message": f"Item Supplier {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Supplier Deletion Error")
        return {"status": "error", "message": str(e)}, 500
