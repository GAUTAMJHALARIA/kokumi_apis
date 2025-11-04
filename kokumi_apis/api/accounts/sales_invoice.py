import frappe


@frappe.whitelist()
def sales_invoice_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Sales Invoice",
        fields=["name", "grand_total"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Sales Invoice")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_sales_invoices(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Sales Invoice",
        fields=["name", "grand_total"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Sales Invoice")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_sales_invoice(name):
    try:
        if frappe.db.exists("Sales Invoice", name):
            doc = frappe.get_doc("Sales Invoice", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Sales Invoice {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Invoice Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_sales_invoice(**kwargs):
    try:
        doc = frappe.new_doc("Sales Invoice")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Sales Invoice created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Invoice Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_sales_invoice(name, **kwargs):
    try:
        if frappe.db.exists("Sales Invoice", name):
            doc = frappe.get_doc("Sales Invoice", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Sales Invoice updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Sales Invoice {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Invoice Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_sales_invoice(name):
    try:
        if frappe.db.exists("Sales Invoice", name):
            frappe.delete_doc("Sales Invoice", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Sales Invoice deleted successfully"}
        return {"status": "error", "message": f"Sales Invoice {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Invoice Deletion Error")
        return {"status": "error", "message": str(e)}, 500
