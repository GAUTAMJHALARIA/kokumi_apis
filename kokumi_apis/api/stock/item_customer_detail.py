import frappe


@frappe.whitelist()
def item_customer_detail_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item Customer Detail",
        fields=["name", "customer_name", "customer_group", "ref_code"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Item Customer Detail")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_item_customer_details(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item Customer Detail",
        fields=["name", "customer_name", "customer_group", "ref_code"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Item Customer Detail")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_item_customer_detail(name):
    try:
        if frappe.db.exists("Item Customer Detail", name):
            doc = frappe.get_doc("Item Customer Detail", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Item Customer Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Customer Detail Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_item_customer_detail(**kwargs):
    try:
        doc = frappe.new_doc("Item Customer Detail")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Item Customer Detail created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Customer Detail Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_item_customer_detail(name, **kwargs):
    try:
        if frappe.db.exists("Item Customer Detail", name):
            doc = frappe.get_doc("Item Customer Detail", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Item Customer Detail updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Item Customer Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Customer Detail Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_item_customer_detail(name):
    try:
        if frappe.db.exists("Item Customer Detail", name):
            frappe.delete_doc("Item Customer Detail", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Item Customer Detail deleted successfully"}
        return {"status": "error", "message": f"Item Customer Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Customer Detail Deletion Error")
        return {"status": "error", "message": str(e)}, 500
