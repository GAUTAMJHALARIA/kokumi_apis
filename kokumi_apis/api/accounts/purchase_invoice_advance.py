import frappe


@frappe.whitelist()
def purchase_invoice_advance_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Invoice Advance",
        fields=["name", "reference_name", "remarks", "advance_amount", "allocated_amount"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Purchase Invoice Advance")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_purchase_invoice_advances(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Invoice Advance",
        fields=["name", "reference_name", "remarks", "advance_amount", "allocated_amount", "difference_posting_date"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Purchase Invoice Advance")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_purchase_invoice_advance(name):
    try:
        if frappe.db.exists("Purchase Invoice Advance", name):
            doc = frappe.get_doc("Purchase Invoice Advance", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Purchase Invoice Advance {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Invoice Advance Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_purchase_invoice_advance(**kwargs):
    try:
        doc = frappe.new_doc("Purchase Invoice Advance")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Purchase Invoice Advance created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Invoice Advance Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_purchase_invoice_advance(name, **kwargs):
    try:
        if frappe.db.exists("Purchase Invoice Advance", name):
            doc = frappe.get_doc("Purchase Invoice Advance", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Purchase Invoice Advance updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Purchase Invoice Advance {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Invoice Advance Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_purchase_invoice_advance(name):
    try:
        if frappe.db.exists("Purchase Invoice Advance", name):
            frappe.delete_doc("Purchase Invoice Advance", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Purchase Invoice Advance deleted successfully"}
        return {"status": "error", "message": f"Purchase Invoice Advance {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Invoice Advance Deletion Error")
        return {"status": "error", "message": str(e)}, 500
