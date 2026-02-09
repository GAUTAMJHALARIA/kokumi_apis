import frappe


@frappe.whitelist()
def supplier_scorecard_scoring_standing_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier Scorecard Scoring Standing",
        fields=["name", "standing_name", "min_grade", "max_grade"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Supplier Scorecard Scoring Standing")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_supplier_scorecard_scoring_standings(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier Scorecard Scoring Standing",
        fields=["name", "standing_name", "min_grade", "max_grade", "parent"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Supplier Scorecard Scoring Standing")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_supplier_scorecard_scoring_standing(name):
    try:
        if frappe.db.exists("Supplier Scorecard Scoring Standing", name):
            doc = frappe.get_doc("Supplier Scorecard Scoring Standing", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Supplier Scorecard Scoring Standing {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Scoring Standing Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_supplier_scorecard_scoring_standing(**kwargs):
    try:
        doc = frappe.new_doc("Supplier Scorecard Scoring Standing")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Supplier Scorecard Scoring Standing created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Scoring Standing Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_supplier_scorecard_scoring_standing(name, **kwargs):
    try:
        if frappe.db.exists("Supplier Scorecard Scoring Standing", name):
            doc = frappe.get_doc("Supplier Scorecard Scoring Standing", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Supplier Scorecard Scoring Standing updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Supplier Scorecard Scoring Standing {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Scoring Standing Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_supplier_scorecard_scoring_standing(name):
    try:
        if frappe.db.exists("Supplier Scorecard Scoring Standing", name):
            frappe.delete_doc("Supplier Scorecard Scoring Standing", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Supplier Scorecard Scoring Standing deleted successfully"}
        return {"status": "error", "message": f"Supplier Scorecard Scoring Standing {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Scoring Standing Deletion Error")
        return {"status": "error", "message": str(e)}, 500
