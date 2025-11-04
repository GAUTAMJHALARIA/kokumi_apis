import frappe


@frappe.whitelist()
def asset_category_account_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Asset Category Account",
        fields=["name", "company_name", "fixed_asset_account", "accumulated_depreciation_account", "depreciation_expense_account"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Asset Category Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_asset_category_accounts(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Asset Category Account",
        fields=["name", "company_name", "fixed_asset_account", "accumulated_depreciation_account", "depreciation_expense_account", "capital_work_in_progress_account"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Asset Category Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_asset_category_account(name):
    try:
        if frappe.db.exists("Asset Category Account", name):
            doc = frappe.get_doc("Asset Category Account", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Asset Category Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Asset Category Account Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_asset_category_account(**kwargs):
    try:
        doc = frappe.new_doc("Asset Category Account")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Asset Category Account created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Asset Category Account Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_asset_category_account(name, **kwargs):
    try:
        if frappe.db.exists("Asset Category Account", name):
            doc = frappe.get_doc("Asset Category Account", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Asset Category Account updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Asset Category Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Asset Category Account Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_asset_category_account(name):
    try:
        if frappe.db.exists("Asset Category Account", name):
            frappe.delete_doc("Asset Category Account", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Asset Category Account deleted successfully"}
        return {"status": "error", "message": f"Asset Category Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Asset Category Account Deletion Error")
        return {"status": "error", "message": str(e)}, 500
