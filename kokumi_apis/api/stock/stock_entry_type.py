import frappe


@frappe.whitelist()
def stock_entry_type_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Stock Entry Type",
        fields=["name", "purpose"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Stock Entry Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_stock_entry_types(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Stock Entry Type",
        fields=["name", "purpose"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Stock Entry Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_stock_entry_type(name):
    try:
        if frappe.db.exists("Stock Entry Type", name):
            doc = frappe.get_doc("Stock Entry Type", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Stock Entry Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Stock Entry Type Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_stock_entry_type(**kwargs):
    try:
        doc = frappe.new_doc("Stock Entry Type")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Stock Entry Type created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Stock Entry Type Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_stock_entry_type(name, **kwargs):
    try:
        if frappe.db.exists("Stock Entry Type", name):
            doc = frappe.get_doc("Stock Entry Type", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Stock Entry Type updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Stock Entry Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Stock Entry Type Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_stock_entry_type(name):
    try:
        if frappe.db.exists("Stock Entry Type", name):
            frappe.delete_doc("Stock Entry Type", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Stock Entry Type deleted successfully"}
        return {"status": "error", "message": f"Stock Entry Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Stock Entry Type Deletion Error")
        return {"status": "error", "message": str(e)}, 500
