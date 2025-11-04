import frappe


@frappe.whitelist()
def report_filter_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Report Filter",
        fields=["name", "fieldname", "label", "fieldtype", "mandatory"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Report Filter")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_report_filters(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Report Filter",
        fields=["name", "fieldname", "label", "fieldtype", "mandatory", "options"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Report Filter")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_report_filter(name):
    try:
        if frappe.db.exists("Report Filter", name):
            doc = frappe.get_doc("Report Filter", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Report Filter {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Report Filter Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_report_filter(**kwargs):
    try:
        doc = frappe.new_doc("Report Filter")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Report Filter created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Report Filter Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_report_filter(name, **kwargs):
    try:
        if frappe.db.exists("Report Filter", name):
            doc = frappe.get_doc("Report Filter", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Report Filter updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Report Filter {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Report Filter Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_report_filter(name):
    try:
        if frappe.db.exists("Report Filter", name):
            frappe.delete_doc("Report Filter", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Report Filter deleted successfully"}
        return {"status": "error", "message": f"Report Filter {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Report Filter Deletion Error")
        return {"status": "error", "message": str(e)}, 500
