import frappe


@frappe.whitelist()
def tax_withholding_category_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Tax Withholding Category",
        fields=["name", "category_name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Tax Withholding Category")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_tax_withholding_categories(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Tax Withholding Category",
        fields=["name", "category_name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Tax Withholding Category")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_tax_withholding_category(name):
    try:
        if frappe.db.exists("Tax Withholding Category", name):
            doc = frappe.get_doc("Tax Withholding Category", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Tax Withholding Category {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Withholding Category Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_tax_withholding_category(**kwargs):
    try:
        doc = frappe.new_doc("Tax Withholding Category")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Tax Withholding Category created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Withholding Category Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_tax_withholding_category(name, **kwargs):
    try:
        if frappe.db.exists("Tax Withholding Category", name):
            doc = frappe.get_doc("Tax Withholding Category", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Tax Withholding Category updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Tax Withholding Category {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Withholding Category Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_tax_withholding_category(name):
    try:
        if frappe.db.exists("Tax Withholding Category", name):
            frappe.delete_doc("Tax Withholding Category", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Tax Withholding Category deleted successfully"}
        return {"status": "error", "message": f"Tax Withholding Category {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Withholding Category Deletion Error")
        return {"status": "error", "message": str(e)}, 500
