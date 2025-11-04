import frappe


@frappe.whitelist()
def workspace_chart_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Workspace Chart",
        fields=["name", "chart_name", "label"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Workspace Chart")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_workspace_charts(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Workspace Chart",
        fields=["name", "chart_name", "label"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Workspace Chart")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_workspace_chart(name):
    try:
        if frappe.db.exists("Workspace Chart", name):
            doc = frappe.get_doc("Workspace Chart", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Workspace Chart {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Chart Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_workspace_chart(**kwargs):
    try:
        doc = frappe.new_doc("Workspace Chart")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Workspace Chart created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Chart Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_workspace_chart(name, **kwargs):
    try:
        if frappe.db.exists("Workspace Chart", name):
            doc = frappe.get_doc("Workspace Chart", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Workspace Chart updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Workspace Chart {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Chart Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_workspace_chart(name):
    try:
        if frappe.db.exists("Workspace Chart", name):
            frappe.delete_doc("Workspace Chart", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Workspace Chart deleted successfully"}
        return {"status": "error", "message": f"Workspace Chart {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workspace Chart Deletion Error")
        return {"status": "error", "message": str(e)}, 500
