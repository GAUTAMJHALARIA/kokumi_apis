import frappe


@frappe.whitelist()
def bank_account_subtype_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Bank Account Subtype",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Bank Account Subtype")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bank_account_subtypes(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Bank Account Subtype",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Bank Account Subtype")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bank_account_subtype(name):
    try:
        if frappe.db.exists("Bank Account Subtype", name):
            doc = frappe.get_doc("Bank Account Subtype", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Bank Account Subtype {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Account Subtype Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_bank_account_subtype(**kwargs):
    try:
        doc = frappe.new_doc("Bank Account Subtype")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Bank Account Subtype created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Account Subtype Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_bank_account_subtype(name, **kwargs):
    try:
        if frappe.db.exists("Bank Account Subtype", name):
            doc = frappe.get_doc("Bank Account Subtype", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Bank Account Subtype updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Bank Account Subtype {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Account Subtype Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_bank_account_subtype(name):
    try:
        if frappe.db.exists("Bank Account Subtype", name):
            frappe.delete_doc("Bank Account Subtype", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Bank Account Subtype deleted successfully"}
        return {"status": "error", "message": f"Bank Account Subtype {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Account Subtype Deletion Error")
        return {"status": "error", "message": str(e)}, 500
