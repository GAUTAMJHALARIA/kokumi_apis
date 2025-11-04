import frappe


@frappe.whitelist()
def request_for_quotation_supplier_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Request for Quotation Supplier",
        fields=["name", "send_email", "supplier", "contact", "email_id"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Request for Quotation Supplier")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_request_for_quotation_suppliers(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Request for Quotation Supplier",
        fields=["name", "send_email", "supplier", "contact", "email_id"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Request for Quotation Supplier")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_request_for_quotation_supplier(name):
    try:
        if frappe.db.exists("Request for Quotation Supplier", name):
            doc = frappe.get_doc("Request for Quotation Supplier", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Request for Quotation Supplier {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Request for Quotation Supplier Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_request_for_quotation_supplier(**kwargs):
    try:
        doc = frappe.new_doc("Request for Quotation Supplier")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Request for Quotation Supplier created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Request for Quotation Supplier Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_request_for_quotation_supplier(name, **kwargs):
    try:
        if frappe.db.exists("Request for Quotation Supplier", name):
            doc = frappe.get_doc("Request for Quotation Supplier", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Request for Quotation Supplier updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Request for Quotation Supplier {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Request for Quotation Supplier Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_request_for_quotation_supplier(name):
    try:
        if frappe.db.exists("Request for Quotation Supplier", name):
            frappe.delete_doc("Request for Quotation Supplier", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Request for Quotation Supplier deleted successfully"}
        return {"status": "error", "message": f"Request for Quotation Supplier {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Request for Quotation Supplier Deletion Error")
        return {"status": "error", "message": str(e)}, 500
