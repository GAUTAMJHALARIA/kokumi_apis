import frappe


@frappe.whitelist()
def monthly_distribution_percentage_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Monthly Distribution Percentage",
        fields=["name", "month", "percentage_allocation"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Monthly Distribution Percentage")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_monthly_distribution_percentages(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Monthly Distribution Percentage",
        fields=["name", "month", "percentage_allocation"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Monthly Distribution Percentage")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_monthly_distribution_percentage(name):
    try:
        if frappe.db.exists("Monthly Distribution Percentage", name):
            doc = frappe.get_doc("Monthly Distribution Percentage", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Monthly Distribution Percentage {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Monthly Distribution Percentage Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_monthly_distribution_percentage(**kwargs):
    try:
        doc = frappe.new_doc("Monthly Distribution Percentage")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Monthly Distribution Percentage created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Monthly Distribution Percentage Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_monthly_distribution_percentage(name, **kwargs):
    try:
        if frappe.db.exists("Monthly Distribution Percentage", name):
            doc = frappe.get_doc("Monthly Distribution Percentage", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Monthly Distribution Percentage updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Monthly Distribution Percentage {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Monthly Distribution Percentage Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_monthly_distribution_percentage(name):
    try:
        if frappe.db.exists("Monthly Distribution Percentage", name):
            frappe.delete_doc("Monthly Distribution Percentage", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Monthly Distribution Percentage deleted successfully"}
        return {"status": "error", "message": f"Monthly Distribution Percentage {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Monthly Distribution Percentage Deletion Error")
        return {"status": "error", "message": str(e)}, 500
