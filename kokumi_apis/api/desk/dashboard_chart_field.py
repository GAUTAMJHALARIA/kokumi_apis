import frappe


@frappe.whitelist()
def dashboard_chart_field_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Dashboard Chart Field",
        fields=["name", "y_field", "color"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Dashboard Chart Field")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_dashboard_chart_fields(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Dashboard Chart Field",
        fields=["name", "y_field", "color"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Dashboard Chart Field")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_dashboard_chart_field(name):
    try:
        if frappe.db.exists("Dashboard Chart Field", name):
            doc = frappe.get_doc("Dashboard Chart Field", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Dashboard Chart Field {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dashboard Chart Field Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_dashboard_chart_field(**kwargs):
    try:
        doc = frappe.new_doc("Dashboard Chart Field")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Dashboard Chart Field created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dashboard Chart Field Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_dashboard_chart_field(name, **kwargs):
    try:
        if frappe.db.exists("Dashboard Chart Field", name):
            doc = frappe.get_doc("Dashboard Chart Field", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Dashboard Chart Field updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Dashboard Chart Field {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dashboard Chart Field Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_dashboard_chart_field(name):
    try:
        if frappe.db.exists("Dashboard Chart Field", name):
            frappe.delete_doc("Dashboard Chart Field", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Dashboard Chart Field deleted successfully"}
        return {"status": "error", "message": f"Dashboard Chart Field {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dashboard Chart Field Deletion Error")
        return {"status": "error", "message": str(e)}, 500
