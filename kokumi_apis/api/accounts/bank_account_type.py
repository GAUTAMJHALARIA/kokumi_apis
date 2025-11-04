import frappe


@frappe.whitelist()
def bank_account_type_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Bank Account Type",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Bank Account Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bank_account_types(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Bank Account Type",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Bank Account Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bank_account_type(name):
    try:
        if frappe.db.exists("Bank Account Type", name):
            doc = frappe.get_doc("Bank Account Type", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Bank Account Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Account Type Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_bank_account_type(**kwargs):
    try:
        doc = frappe.new_doc("Bank Account Type")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Bank Account Type created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Account Type Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_bank_account_type(name, **kwargs):
    try:
        if frappe.db.exists("Bank Account Type", name):
            doc = frappe.get_doc("Bank Account Type", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Bank Account Type updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Bank Account Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Account Type Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_bank_account_type(name):
    try:
        if frappe.db.exists("Bank Account Type", name):
            frappe.delete_doc("Bank Account Type", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Bank Account Type deleted successfully"}
        return {"status": "error", "message": f"Bank Account Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Account Type Deletion Error")
        return {"status": "error", "message": str(e)}, 500
