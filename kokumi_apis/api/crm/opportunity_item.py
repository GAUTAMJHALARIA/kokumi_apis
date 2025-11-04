import frappe


@frappe.whitelist()
def opportunity_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Opportunity Item",
        fields=["name", "item_code", "qty", "rate", "amount"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Opportunity Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_opportunity_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Opportunity Item",
        fields=["name", "item_code", "qty", "rate", "amount"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Opportunity Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_opportunity_item(name):
    try:
        if frappe.db.exists("Opportunity Item", name):
            doc = frappe.get_doc("Opportunity Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Opportunity Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Opportunity Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_opportunity_item(**kwargs):
    try:
        doc = frappe.new_doc("Opportunity Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Opportunity Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Opportunity Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_opportunity_item(name, **kwargs):
    try:
        if frappe.db.exists("Opportunity Item", name):
            doc = frappe.get_doc("Opportunity Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Opportunity Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Opportunity Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Opportunity Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_opportunity_item(name):
    try:
        if frappe.db.exists("Opportunity Item", name):
            frappe.delete_doc("Opportunity Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Opportunity Item deleted successfully"}
        return {"status": "error", "message": f"Opportunity Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Opportunity Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
