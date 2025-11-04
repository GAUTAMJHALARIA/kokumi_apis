import frappe


@frappe.whitelist()
def stock_entry_detail_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Stock Entry Detail",
        fields=["name", "s_warehouse", "t_warehouse", "item_code", "qty"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Stock Entry Detail")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_stock_entry_details(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Stock Entry Detail",
        fields=["name", "s_warehouse", "t_warehouse", "item_code", "qty", "basic_rate"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Stock Entry Detail")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_stock_entry_detail(name):
    try:
        if frappe.db.exists("Stock Entry Detail", name):
            doc = frappe.get_doc("Stock Entry Detail", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Stock Entry Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Stock Entry Detail Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_stock_entry_detail(**kwargs):
    try:
        doc = frappe.new_doc("Stock Entry Detail")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Stock Entry Detail created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Stock Entry Detail Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_stock_entry_detail(name, **kwargs):
    try:
        if frappe.db.exists("Stock Entry Detail", name):
            doc = frappe.get_doc("Stock Entry Detail", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Stock Entry Detail updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Stock Entry Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Stock Entry Detail Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_stock_entry_detail(name):
    try:
        if frappe.db.exists("Stock Entry Detail", name):
            frappe.delete_doc("Stock Entry Detail", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Stock Entry Detail deleted successfully"}
        return {"status": "error", "message": f"Stock Entry Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Stock Entry Detail Deletion Error")
        return {"status": "error", "message": str(e)}, 500
