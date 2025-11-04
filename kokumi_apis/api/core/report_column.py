import frappe


@frappe.whitelist()
def report_column_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Report Column",
        fields=["name", "fieldname", "label", "fieldtype"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Report Column")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_report_columns(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Report Column",
        fields=["name", "fieldname", "label", "fieldtype"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Report Column")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_report_column(name):
    try:
        if frappe.db.exists("Report Column", name):
            doc = frappe.get_doc("Report Column", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Report Column {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Report Column Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_report_column(**kwargs):
    try:
        doc = frappe.new_doc("Report Column")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Report Column created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Report Column Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_report_column(name, **kwargs):
    try:
        if frappe.db.exists("Report Column", name):
            doc = frappe.get_doc("Report Column", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Report Column updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Report Column {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Report Column Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_report_column(name):
    try:
        if frappe.db.exists("Report Column", name):
            frappe.delete_doc("Report Column", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Report Column deleted successfully"}
        return {"status": "error", "message": f"Report Column {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Report Column Deletion Error")
        return {"status": "error", "message": str(e)}, 500
