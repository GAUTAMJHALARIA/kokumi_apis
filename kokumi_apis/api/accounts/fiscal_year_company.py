import frappe


@frappe.whitelist()
def fiscal_year_company_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Fiscal Year Company",
        fields=["name", "company"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Fiscal Year Company")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_fiscal_year_companies(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Fiscal Year Company",
        fields=["name", "company"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Fiscal Year Company")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_fiscal_year_company(name):
    try:
        if frappe.db.exists("Fiscal Year Company", name):
            doc = frappe.get_doc("Fiscal Year Company", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Fiscal Year Company {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Fiscal Year Company Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_fiscal_year_company(**kwargs):
    try:
        doc = frappe.new_doc("Fiscal Year Company")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Fiscal Year Company created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Fiscal Year Company Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_fiscal_year_company(name, **kwargs):
    try:
        if frappe.db.exists("Fiscal Year Company", name):
            doc = frappe.get_doc("Fiscal Year Company", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Fiscal Year Company updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Fiscal Year Company {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Fiscal Year Company Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_fiscal_year_company(name):
    try:
        if frappe.db.exists("Fiscal Year Company", name):
            frappe.delete_doc("Fiscal Year Company", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Fiscal Year Company deleted successfully"}
        return {"status": "error", "message": f"Fiscal Year Company {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Fiscal Year Company Deletion Error")
        return {"status": "error", "message": str(e)}, 500
