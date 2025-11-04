import frappe


@frappe.whitelist()
def monthly_distribution_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Monthly Distribution",
        fields=["name", "distribution_id", "fiscal_year"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Monthly Distribution")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_monthly_distributions(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Monthly Distribution",
        fields=["name", "distribution_id", "fiscal_year"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Monthly Distribution")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_monthly_distribution(name):
    try:
        if frappe.db.exists("Monthly Distribution", name):
            doc = frappe.get_doc("Monthly Distribution", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Monthly Distribution {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Monthly Distribution Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_monthly_distribution(**kwargs):
    try:
        doc = frappe.new_doc("Monthly Distribution")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Monthly Distribution created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Monthly Distribution Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_monthly_distribution(name, **kwargs):
    try:
        if frappe.db.exists("Monthly Distribution", name):
            doc = frappe.get_doc("Monthly Distribution", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Monthly Distribution updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Monthly Distribution {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Monthly Distribution Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_monthly_distribution(name):
    try:
        if frappe.db.exists("Monthly Distribution", name):
            frappe.delete_doc("Monthly Distribution", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Monthly Distribution deleted successfully"}
        return {"status": "error", "message": f"Monthly Distribution {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Monthly Distribution Deletion Error")
        return {"status": "error", "message": str(e)}, 500
