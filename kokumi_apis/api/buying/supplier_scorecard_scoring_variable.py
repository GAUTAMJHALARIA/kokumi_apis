import frappe


@frappe.whitelist()
def supplier_scorecard_scoring_variable_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier Scorecard Scoring Variable",
        fields=["name", "variable_name", "path"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Supplier Scorecard Scoring Variable")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_supplier_scorecard_scoring_variables(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier Scorecard Scoring Variable",
        fields=["name", "variable_name", "path", "param_name", "parent"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Supplier Scorecard Scoring Variable")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_supplier_scorecard_scoring_variable(name):
    try:
        if frappe.db.exists("Supplier Scorecard Scoring Variable", name):
            doc = frappe.get_doc("Supplier Scorecard Scoring Variable", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Supplier Scorecard Scoring Variable {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Scoring Variable Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_supplier_scorecard_scoring_variable(**kwargs):
    try:
        doc = frappe.new_doc("Supplier Scorecard Scoring Variable")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Supplier Scorecard Scoring Variable created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Scoring Variable Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_supplier_scorecard_scoring_variable(name, **kwargs):
    try:
        if frappe.db.exists("Supplier Scorecard Scoring Variable", name):
            doc = frappe.get_doc("Supplier Scorecard Scoring Variable", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Supplier Scorecard Scoring Variable updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Supplier Scorecard Scoring Variable {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Scoring Variable Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_supplier_scorecard_scoring_variable(name):
    try:
        if frappe.db.exists("Supplier Scorecard Scoring Variable", name):
            frappe.delete_doc("Supplier Scorecard Scoring Variable", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Supplier Scorecard Scoring Variable deleted successfully"}
        return {"status": "error", "message": f"Supplier Scorecard Scoring Variable {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Scoring Variable Deletion Error")
        return {"status": "error", "message": str(e)}, 500
