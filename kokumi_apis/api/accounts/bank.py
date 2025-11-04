import frappe


@frappe.whitelist()
def bank_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Bank",
        fields=["name", "swift_number"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Bank")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_banks(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Bank",
        fields=["name", "swift_number"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Bank")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bank(name):
    try:
        if frappe.db.exists("Bank", name):
            doc = frappe.get_doc("Bank", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Bank {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_bank(**kwargs):
    try:
        doc = frappe.new_doc("Bank")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Bank created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_bank(name, **kwargs):
    try:
        if frappe.db.exists("Bank", name):
            doc = frappe.get_doc("Bank", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Bank updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Bank {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_bank(name):
    try:
        if frappe.db.exists("Bank", name):
            frappe.delete_doc("Bank", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Bank deleted successfully"}
        return {"status": "error", "message": f"Bank {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Deletion Error")
        return {"status": "error", "message": str(e)}, 500
