import frappe


@frappe.whitelist()
def party_specific_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Party Specific Item",
        fields=["name", "party", "party_type", "restrict_based_on"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Party Specific Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_party_specific_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Party Specific Item",
        fields=["name", "party", "party_type", "restrict_based_on", "based_on_value"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Party Specific Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_party_specific_item(name):
    try:
        if frappe.db.exists("Party Specific Item", name):
            doc = frappe.get_doc("Party Specific Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Party Specific Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Party Specific Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_party_specific_item(**kwargs):
    try:
        doc = frappe.new_doc("Party Specific Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Party Specific Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Party Specific Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_party_specific_item(name, **kwargs):
    try:
        if frappe.db.exists("Party Specific Item", name):
            doc = frappe.get_doc("Party Specific Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Party Specific Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Party Specific Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Party Specific Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_party_specific_item(name):
    try:
        if frappe.db.exists("Party Specific Item", name):
            frappe.delete_doc("Party Specific Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Party Specific Item deleted successfully"}
        return {"status": "error", "message": f"Party Specific Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Party Specific Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
