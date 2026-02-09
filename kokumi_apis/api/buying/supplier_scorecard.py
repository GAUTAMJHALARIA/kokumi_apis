import frappe


@frappe.whitelist()
def supplier_scorecard_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier Scorecard",
        fields=["name", "supplier", "supplier_name", "status"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Supplier Scorecard")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_supplier_scorecards(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier Scorecard",
        fields=["name", "supplier", "supplier_name", "status", "period_name", "total_score"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Supplier Scorecard")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_supplier_scorecard(name):
    try:
        if frappe.db.exists("Supplier Scorecard", name):
            doc = frappe.get_doc("Supplier Scorecard", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Supplier Scorecard {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_supplier_scorecard(**kwargs):
    try:
        doc = frappe.new_doc("Supplier Scorecard")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Supplier Scorecard created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_supplier_scorecard(name, **kwargs):
    try:
        if frappe.db.exists("Supplier Scorecard", name):
            doc = frappe.get_doc("Supplier Scorecard", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Supplier Scorecard updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Supplier Scorecard {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_supplier_scorecard(name):
    try:
        if frappe.db.exists("Supplier Scorecard", name):
            frappe.delete_doc("Supplier Scorecard", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Supplier Scorecard deleted successfully"}
        return {"status": "error", "message": f"Supplier Scorecard {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Deletion Error")
        return {"status": "error", "message": str(e)}, 500
