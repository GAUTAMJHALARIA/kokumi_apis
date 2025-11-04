import frappe


@frappe.whitelist()
def tax_withholding_account_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Tax Withholding Account",
        fields=["name", "company", "account"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Tax Withholding Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_tax_withholding_accounts(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Tax Withholding Account",
        fields=["name", "company", "account"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Tax Withholding Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_tax_withholding_account(name):
    try:
        if frappe.db.exists("Tax Withholding Account", name):
            doc = frappe.get_doc("Tax Withholding Account", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Tax Withholding Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Withholding Account Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_tax_withholding_account(**kwargs):
    try:
        doc = frappe.new_doc("Tax Withholding Account")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Tax Withholding Account created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Withholding Account Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_tax_withholding_account(name, **kwargs):
    try:
        if frappe.db.exists("Tax Withholding Account", name):
            doc = frappe.get_doc("Tax Withholding Account", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Tax Withholding Account updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Tax Withholding Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Withholding Account Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_tax_withholding_account(name):
    try:
        if frappe.db.exists("Tax Withholding Account", name):
            frappe.delete_doc("Tax Withholding Account", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Tax Withholding Account deleted successfully"}
        return {"status": "error", "message": f"Tax Withholding Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Withholding Account Deletion Error")
        return {"status": "error", "message": str(e)}, 500
