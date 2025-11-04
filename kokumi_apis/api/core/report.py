import frappe


@frappe.whitelist()
def report_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Report",
        fields=["name", "ref_doctype", "is_standard"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Report")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_reports(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Report",
        fields=["name", "ref_doctype", "is_standard"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Report")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_report(name):
    try:
        if frappe.db.exists("Report", name):
            doc = frappe.get_doc("Report", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Report {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Report Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_report(**kwargs):
    try:
        doc = frappe.new_doc("Report")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Report created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Report Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_report(name, **kwargs):
    try:
        if frappe.db.exists("Report", name):
            doc = frappe.get_doc("Report", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Report updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Report {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Report Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_report(name):
    try:
        if frappe.db.exists("Report", name):
            frappe.delete_doc("Report", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Report deleted successfully"}
        return {"status": "error", "message": f"Report {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Report Deletion Error")
        return {"status": "error", "message": str(e)}, 500
