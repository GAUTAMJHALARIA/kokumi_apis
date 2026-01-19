import frappe


@frappe.whitelist()
def account_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Account",
        fields=["name", "account_name", "company", "is_group", "account_type"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_accounts(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Account",
        fields=[
            "name",
            "account_name",
            "account_number",
            "company",
            "parent_account",
            "account_type",
            "root_type",
            "report_type",
            "is_group",
            "disabled",
        ],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_account(name):
    try:
        if frappe.db.exists("Account", name):
            doc = frappe.get_doc("Account", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Account Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_account(**kwargs):
    try:
        doc = frappe.new_doc("Account")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {
            "status": "success",
            "message": "Account created successfully",
            "data": doc.as_dict(),
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Account Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_account(name, **kwargs):
    try:
        if frappe.db.exists("Account", name):
            doc = frappe.get_doc("Account", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Account updated successfully",
                "data": doc.as_dict(),
            }
        return {"status": "error", "message": f"Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Account Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_account(name):
    try:
        if frappe.db.exists("Account", name):
            frappe.delete_doc("Account", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Account deleted successfully"}
        return {"status": "error", "message": f"Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Account Deletion Error")
        return {"status": "error", "message": str(e)}, 500
