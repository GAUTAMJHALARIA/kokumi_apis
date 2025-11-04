import frappe


@frappe.whitelist()
def bank_transaction_mapping_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Bank Transaction Mapping",
        fields=["name", "bank_transaction_field", "file_field"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Bank Transaction Mapping")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bank_transaction_mappings(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Bank Transaction Mapping",
        fields=["name", "bank_transaction_field", "file_field"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Bank Transaction Mapping")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_bank_transaction_mapping(name):
    try:
        if frappe.db.exists("Bank Transaction Mapping", name):
            doc = frappe.get_doc("Bank Transaction Mapping", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Bank Transaction Mapping {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Transaction Mapping Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_bank_transaction_mapping(**kwargs):
    try:
        doc = frappe.new_doc("Bank Transaction Mapping")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Bank Transaction Mapping created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Transaction Mapping Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_bank_transaction_mapping(name, **kwargs):
    try:
        if frappe.db.exists("Bank Transaction Mapping", name):
            doc = frappe.get_doc("Bank Transaction Mapping", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Bank Transaction Mapping updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Bank Transaction Mapping {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Transaction Mapping Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_bank_transaction_mapping(name):
    try:
        if frappe.db.exists("Bank Transaction Mapping", name):
            frappe.delete_doc("Bank Transaction Mapping", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Bank Transaction Mapping deleted successfully"}
        return {"status": "error", "message": f"Bank Transaction Mapping {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Bank Transaction Mapping Deletion Error")
        return {"status": "error", "message": str(e)}, 500
