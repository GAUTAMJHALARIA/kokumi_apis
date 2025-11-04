import frappe


@frappe.whitelist()
def advance_tax_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Advance Tax",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Advance Tax")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_advance_taxes(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Advance Tax",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Advance Tax")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_advance_tax(name):
    try:
        if frappe.db.exists("Advance Tax", name):
            doc = frappe.get_doc("Advance Tax", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Advance Tax {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Advance Tax Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_advance_tax(**kwargs):
    try:
        doc = frappe.new_doc("Advance Tax")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Advance Tax created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Advance Tax Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_advance_tax(name, **kwargs):
    try:
        if frappe.db.exists("Advance Tax", name):
            doc = frappe.get_doc("Advance Tax", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Advance Tax updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Advance Tax {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Advance Tax Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_advance_tax(name):
    try:
        if frappe.db.exists("Advance Tax", name):
            frappe.delete_doc("Advance Tax", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Advance Tax deleted successfully"}
        return {"status": "error", "message": f"Advance Tax {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Advance Tax Deletion Error")
        return {"status": "error", "message": str(e)}, 500
