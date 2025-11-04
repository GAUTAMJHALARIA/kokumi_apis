import frappe


@frappe.whitelist()
def stock_entry_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Stock Entry",
        fields=["name", "stock_entry_type", "purpose", "from_warehouse", "to_warehouse"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Stock Entry")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_stock_entries(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Stock Entry",
        fields=["name", "stock_entry_type", "purpose", "from_warehouse", "to_warehouse", "per_transferred", "is_return"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Stock Entry")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_stock_entry(name):
    try:
        if frappe.db.exists("Stock Entry", name):
            doc = frappe.get_doc("Stock Entry", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Stock Entry {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Stock Entry Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_stock_entry(**kwargs):
    try:
        doc = frappe.new_doc("Stock Entry")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Stock Entry created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Stock Entry Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_stock_entry(name, **kwargs):
    try:
        if frappe.db.exists("Stock Entry", name):
            doc = frappe.get_doc("Stock Entry", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Stock Entry updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Stock Entry {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Stock Entry Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_stock_entry(name):
    try:
        if frappe.db.exists("Stock Entry", name):
            frappe.delete_doc("Stock Entry", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Stock Entry deleted successfully"}
        return {"status": "error", "message": f"Stock Entry {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Stock Entry Deletion Error")
        return {"status": "error", "message": str(e)}, 500
