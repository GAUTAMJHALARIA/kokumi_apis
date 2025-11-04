import frappe


@frappe.whitelist()
def cost_center_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Cost Center",
        fields=["name", "cost_center_name", "cost_center_number", "parent_cost_center", "company"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Cost Center")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_cost_centers(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Cost Center",
        fields=["name", "cost_center_name", "cost_center_number", "parent_cost_center", "company"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Cost Center")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_cost_center(name):
    try:
        if frappe.db.exists("Cost Center", name):
            doc = frappe.get_doc("Cost Center", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Cost Center {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Cost Center Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_cost_center(**kwargs):
    try:
        doc = frappe.new_doc("Cost Center")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Cost Center created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Cost Center Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_cost_center(name, **kwargs):
    try:
        if frappe.db.exists("Cost Center", name):
            doc = frappe.get_doc("Cost Center", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Cost Center updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Cost Center {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Cost Center Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_cost_center(name):
    try:
        if frappe.db.exists("Cost Center", name):
            frappe.delete_doc("Cost Center", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Cost Center deleted successfully"}
        return {"status": "error", "message": f"Cost Center {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Cost Center Deletion Error")
        return {"status": "error", "message": str(e)}, 500
