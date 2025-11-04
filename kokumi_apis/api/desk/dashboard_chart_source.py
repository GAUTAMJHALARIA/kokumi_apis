import frappe


@frappe.whitelist()
def dashboard_chart_source_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Dashboard Chart Source",
        fields=["name", "source_name", "module"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Dashboard Chart Source")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_dashboard_chart_sources(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Dashboard Chart Source",
        fields=["name", "source_name", "module"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Dashboard Chart Source")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_dashboard_chart_source(name):
    try:
        if frappe.db.exists("Dashboard Chart Source", name):
            doc = frappe.get_doc("Dashboard Chart Source", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Dashboard Chart Source {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dashboard Chart Source Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_dashboard_chart_source(**kwargs):
    try:
        doc = frappe.new_doc("Dashboard Chart Source")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Dashboard Chart Source created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dashboard Chart Source Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_dashboard_chart_source(name, **kwargs):
    try:
        if frappe.db.exists("Dashboard Chart Source", name):
            doc = frappe.get_doc("Dashboard Chart Source", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Dashboard Chart Source updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Dashboard Chart Source {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dashboard Chart Source Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_dashboard_chart_source(name):
    try:
        if frappe.db.exists("Dashboard Chart Source", name):
            frappe.delete_doc("Dashboard Chart Source", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Dashboard Chart Source deleted successfully"}
        return {"status": "error", "message": f"Dashboard Chart Source {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dashboard Chart Source Deletion Error")
        return {"status": "error", "message": str(e)}, 500
