import frappe


@frappe.whitelist()
def supplier_scorecard_variable_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier Scorecard Variable",
        fields=["name", "variable_label", "path"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Supplier Scorecard Variable")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_supplier_scorecard_variables(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier Scorecard Variable",
        fields=["name", "variable_label", "path", "param_name", "description"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Supplier Scorecard Variable")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_supplier_scorecard_variable(name):
    try:
        if frappe.db.exists("Supplier Scorecard Variable", name):
            doc = frappe.get_doc("Supplier Scorecard Variable", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Supplier Scorecard Variable {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Variable Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_supplier_scorecard_variable(**kwargs):
    try:
        doc = frappe.new_doc("Supplier Scorecard Variable")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Supplier Scorecard Variable created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Variable Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_supplier_scorecard_variable(name, **kwargs):
    try:
        if frappe.db.exists("Supplier Scorecard Variable", name):
            doc = frappe.get_doc("Supplier Scorecard Variable", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Supplier Scorecard Variable updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Supplier Scorecard Variable {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Variable Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_supplier_scorecard_variable(name):
    try:
        if frappe.db.exists("Supplier Scorecard Variable", name):
            frappe.delete_doc("Supplier Scorecard Variable", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Supplier Scorecard Variable deleted successfully"}
        return {"status": "error", "message": f"Supplier Scorecard Variable {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Scorecard Variable Deletion Error")
        return {"status": "error", "message": str(e)}, 500
