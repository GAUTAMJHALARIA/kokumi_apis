import frappe


@frappe.whitelist()
def supplier_scorecard_period_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier Scorecard Period",
        fields=["name", "period_name", "start_date", "end_date"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Supplier Scorecard Period")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_supplier_scorecard_periods(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier Scorecard Period",
        fields=["name", "period_name", "start_date", "end_date"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Supplier Scorecard Period")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_supplier_scorecard_period(name):
    try:
        if frappe.db.exists("Supplier Scorecard Period", name):
            doc = frappe.get_doc("Supplier Scorecard Period", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Supplier Scorecard Period {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Period Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_supplier_scorecard_period(**kwargs):
    try:
        doc = frappe.new_doc("Supplier Scorecard Period")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Supplier Scorecard Period created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Period Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_supplier_scorecard_period(name, **kwargs):
    try:
        if frappe.db.exists("Supplier Scorecard Period", name):
            doc = frappe.get_doc("Supplier Scorecard Period", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Supplier Scorecard Period updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Supplier Scorecard Period {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Period Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_supplier_scorecard_period(name):
    try:
        if frappe.db.exists("Supplier Scorecard Period", name):
            frappe.delete_doc("Supplier Scorecard Period", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Supplier Scorecard Period deleted successfully"}
        return {"status": "error", "message": f"Supplier Scorecard Period {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Period Deletion Error")
        return {"status": "error", "message": str(e)}, 500
