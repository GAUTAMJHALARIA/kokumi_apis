import frappe


@frappe.whitelist()
def workspace_number_card_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Workspace Number Card",
        fields=["name", "number_card_name", "label"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Workspace Number Card")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_workspace_number_cards(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Workspace Number Card",
        fields=["name", "number_card_name", "label"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Workspace Number Card")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_workspace_number_card(name):
    try:
        if frappe.db.exists("Workspace Number Card", name):
            doc = frappe.get_doc("Workspace Number Card", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Workspace Number Card {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Number Card Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_workspace_number_card(**kwargs):
    try:
        doc = frappe.new_doc("Workspace Number Card")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Workspace Number Card created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Number Card Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_workspace_number_card(name, **kwargs):
    try:
        if frappe.db.exists("Workspace Number Card", name):
            doc = frappe.get_doc("Workspace Number Card", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Workspace Number Card updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Workspace Number Card {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Number Card Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_workspace_number_card(name):
    try:
        if frappe.db.exists("Workspace Number Card", name):
            frappe.delete_doc("Workspace Number Card", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Workspace Number Card deleted successfully"}
        return {"status": "error", "message": f"Workspace Number Card {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Number Card Deletion Error")
        return {"status": "error", "message": str(e)}, 500
