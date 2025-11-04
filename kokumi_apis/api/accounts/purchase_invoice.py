import frappe


@frappe.whitelist()
def purchase_invoice_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Invoice",
        fields=["name", "posting_date", "grand_total"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Purchase Invoice")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_purchase_invoices(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Invoice",
        fields=["name", "posting_date", "grand_total"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Purchase Invoice")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_purchase_invoice(name):
    try:
        if frappe.db.exists("Purchase Invoice", name):
            doc = frappe.get_doc("Purchase Invoice", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Purchase Invoice {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Invoice Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_purchase_invoice(**kwargs):
    try:
        doc = frappe.new_doc("Purchase Invoice")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Purchase Invoice created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Invoice Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_purchase_invoice(name, **kwargs):
    try:
        if frappe.db.exists("Purchase Invoice", name):
            doc = frappe.get_doc("Purchase Invoice", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Purchase Invoice updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Purchase Invoice {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Invoice Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_purchase_invoice(name):
    try:
        if frappe.db.exists("Purchase Invoice", name):
            frappe.delete_doc("Purchase Invoice", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Purchase Invoice deleted successfully"}
        return {"status": "error", "message": f"Purchase Invoice {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Invoice Deletion Error")
        return {"status": "error", "message": str(e)}, 500
