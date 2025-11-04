import frappe


@frappe.whitelist()
def allowed_to_transact_with_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Allowed To Transact With",
        fields=["name", "company"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Allowed To Transact With")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_allowed_to_transact_withs(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Allowed To Transact With",
        fields=["name", "company"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Allowed To Transact With")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_allowed_to_transact_with(name):
    try:
        if frappe.db.exists("Allowed To Transact With", name):
            doc = frappe.get_doc("Allowed To Transact With", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Allowed To Transact With {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Allowed To Transact With Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_allowed_to_transact_with(**kwargs):
    try:
        doc = frappe.new_doc("Allowed To Transact With")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Allowed To Transact With created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Allowed To Transact With Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_allowed_to_transact_with(name, **kwargs):
    try:
        if frappe.db.exists("Allowed To Transact With", name):
            doc = frappe.get_doc("Allowed To Transact With", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Allowed To Transact With updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Allowed To Transact With {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Allowed To Transact With Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_allowed_to_transact_with(name):
    try:
        if frappe.db.exists("Allowed To Transact With", name):
            frappe.delete_doc("Allowed To Transact With", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Allowed To Transact With deleted successfully"}
        return {"status": "error", "message": f"Allowed To Transact With {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Allowed To Transact With Deletion Error")
        return {"status": "error", "message": str(e)}, 500
