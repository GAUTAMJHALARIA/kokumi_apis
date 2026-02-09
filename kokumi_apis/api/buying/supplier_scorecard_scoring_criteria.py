import frappe


@frappe.whitelist()
def supplier_scorecard_scoring_criteria_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier Scorecard Scoring Criteria",
        fields=["name", "criteria_name", "weight"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Supplier Scorecard Scoring Criteria")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_supplier_scorecard_scoring_criterias(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier Scorecard Scoring Criteria",
        fields=["name", "criteria_name", "weight", "parent"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Supplier Scorecard Scoring Criteria")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_supplier_scorecard_scoring_criteria(name):
    try:
        if frappe.db.exists("Supplier Scorecard Scoring Criteria", name):
            doc = frappe.get_doc("Supplier Scorecard Scoring Criteria", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Supplier Scorecard Scoring Criteria {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Scoring Criteria Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_supplier_scorecard_scoring_criteria(**kwargs):
    try:
        doc = frappe.new_doc("Supplier Scorecard Scoring Criteria")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Supplier Scorecard Scoring Criteria created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Scoring Criteria Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_supplier_scorecard_scoring_criteria(name, **kwargs):
    try:
        if frappe.db.exists("Supplier Scorecard Scoring Criteria", name):
            doc = frappe.get_doc("Supplier Scorecard Scoring Criteria", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Supplier Scorecard Scoring Criteria updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Supplier Scorecard Scoring Criteria {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Scoring Criteria Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_supplier_scorecard_scoring_criteria(name):
    try:
        if frappe.db.exists("Supplier Scorecard Scoring Criteria", name):
            frappe.delete_doc("Supplier Scorecard Scoring Criteria", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Supplier Scorecard Scoring Criteria deleted successfully"}
        return {"status": "error", "message": f"Supplier Scorecard Scoring Criteria {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Scoring Criteria Deletion Error")
        return {"status": "error", "message": str(e)}, 500
