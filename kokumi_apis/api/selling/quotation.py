import frappe


@frappe.whitelist()
def quotation_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Quotation",
        fields=["name", "transaction_date", "grand_total", "status"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Quotation")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_quotations(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Quotation",
        fields=["name", "transaction_date", "grand_total", "status"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Quotation")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_quotation(name):
    try:
        if frappe.db.exists("Quotation", name):
            doc = frappe.get_doc("Quotation", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Quotation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quotation Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_quotation(**kwargs):
    try:
        doc = frappe.new_doc("Quotation")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Quotation created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quotation Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_quotation(name, **kwargs):
    try:
        if frappe.db.exists("Quotation", name):
            doc = frappe.get_doc("Quotation", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Quotation updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Quotation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quotation Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_quotation(name):
    try:
        if frappe.db.exists("Quotation", name):
            frappe.delete_doc("Quotation", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Quotation deleted successfully"}
        return {"status": "error", "message": f"Quotation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Quotation Deletion Error")
        return {"status": "error", "message": str(e)}, 500
