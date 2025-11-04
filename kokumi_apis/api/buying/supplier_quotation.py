import frappe


@frappe.whitelist()
def supplier_quotation_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier Quotation",
        fields=["name", "transaction_date", "grand_total", "valid_till"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Supplier Quotation")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_supplier_quotations(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier Quotation",
        fields=["name", "transaction_date", "grand_total", "valid_till"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Supplier Quotation")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_supplier_quotation(name):
    try:
        if frappe.db.exists("Supplier Quotation", name):
            doc = frappe.get_doc("Supplier Quotation", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Supplier Quotation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Quotation Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_supplier_quotation(**kwargs):
    try:
        doc = frappe.new_doc("Supplier Quotation")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Supplier Quotation created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Quotation Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_supplier_quotation(name, **kwargs):
    try:
        if frappe.db.exists("Supplier Quotation", name):
            doc = frappe.get_doc("Supplier Quotation", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Supplier Quotation updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Supplier Quotation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Quotation Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_supplier_quotation(name):
    try:
        if frappe.db.exists("Supplier Quotation", name):
            frappe.delete_doc("Supplier Quotation", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Supplier Quotation deleted successfully"}
        return {"status": "error", "message": f"Supplier Quotation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Quotation Deletion Error")
        return {"status": "error", "message": str(e)}, 500
