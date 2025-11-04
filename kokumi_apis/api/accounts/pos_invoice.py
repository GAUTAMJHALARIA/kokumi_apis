import frappe


@frappe.whitelist()
def pos_invoice_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "POS Invoice",
        fields=["name", "grand_total"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("POS Invoice")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pos_invoices(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "POS Invoice",
        fields=["name", "grand_total"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("POS Invoice")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pos_invoice(name):
    try:
        if frappe.db.exists("POS Invoice", name):
            doc = frappe.get_doc("POS Invoice", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"POS Invoice {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Invoice Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_pos_invoice(**kwargs):
    try:
        doc = frappe.new_doc("POS Invoice")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "POS Invoice created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Invoice Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_pos_invoice(name, **kwargs):
    try:
        if frappe.db.exists("POS Invoice", name):
            doc = frappe.get_doc("POS Invoice", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "POS Invoice updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"POS Invoice {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Invoice Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_pos_invoice(name):
    try:
        if frappe.db.exists("POS Invoice", name):
            frappe.delete_doc("POS Invoice", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "POS Invoice deleted successfully"}
        return {"status": "error", "message": f"POS Invoice {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Invoice Deletion Error")
        return {"status": "error", "message": str(e)}, 500
