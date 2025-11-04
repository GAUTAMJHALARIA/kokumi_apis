import frappe


@frappe.whitelist()
def dashboard_chart_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Dashboard Chart",
        fields=["name", "chart_name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Dashboard Chart")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_dashboard_charts(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Dashboard Chart",
        fields=["name", "chart_name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Dashboard Chart")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_dashboard_chart(name):
    try:
        if frappe.db.exists("Dashboard Chart", name):
            doc = frappe.get_doc("Dashboard Chart", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Dashboard Chart {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dashboard Chart Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_dashboard_chart(**kwargs):
    try:
        doc = frappe.new_doc("Dashboard Chart")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Dashboard Chart created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dashboard Chart Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_dashboard_chart(name, **kwargs):
    try:
        if frappe.db.exists("Dashboard Chart", name):
            doc = frappe.get_doc("Dashboard Chart", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Dashboard Chart updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Dashboard Chart {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dashboard Chart Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_dashboard_chart(name):
    try:
        if frappe.db.exists("Dashboard Chart", name):
            frappe.delete_doc("Dashboard Chart", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Dashboard Chart deleted successfully"}
        return {"status": "error", "message": f"Dashboard Chart {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Dashboard Chart Deletion Error")
        return {"status": "error", "message": str(e)}, 500
