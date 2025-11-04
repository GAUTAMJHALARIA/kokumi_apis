import frappe


@frappe.whitelist()
def tax_withholding_rate_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Tax Withholding Rate",
        fields=["name", "tax_withholding_rate", "single_threshold", "cumulative_threshold", "from_date"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Tax Withholding Rate")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_tax_withholding_rates(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Tax Withholding Rate",
        fields=["name", "tax_withholding_rate", "single_threshold", "cumulative_threshold", "from_date", "to_date"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Tax Withholding Rate")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_tax_withholding_rate(name):
    try:
        if frappe.db.exists("Tax Withholding Rate", name):
            doc = frappe.get_doc("Tax Withholding Rate", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Tax Withholding Rate {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Withholding Rate Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_tax_withholding_rate(**kwargs):
    try:
        doc = frappe.new_doc("Tax Withholding Rate")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Tax Withholding Rate created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Withholding Rate Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_tax_withholding_rate(name, **kwargs):
    try:
        if frappe.db.exists("Tax Withholding Rate", name):
            doc = frappe.get_doc("Tax Withholding Rate", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Tax Withholding Rate updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Tax Withholding Rate {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Withholding Rate Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_tax_withholding_rate(name):
    try:
        if frappe.db.exists("Tax Withholding Rate", name):
            frappe.delete_doc("Tax Withholding Rate", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Tax Withholding Rate deleted successfully"}
        return {"status": "error", "message": f"Tax Withholding Rate {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Withholding Rate Deletion Error")
        return {"status": "error", "message": str(e)}, 500
