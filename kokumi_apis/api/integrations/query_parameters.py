import frappe


@frappe.whitelist()
def query_parameters_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Query Parameters",
        fields=["name", "key", "value"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Query Parameters")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_query_parameterses(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Query Parameters",
        fields=["name", "key", "value"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Query Parameters")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_query_parameters(name):
    try:
        if frappe.db.exists("Query Parameters", name):
            doc = frappe.get_doc("Query Parameters", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Query Parameters {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Query Parameters Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_query_parameters(**kwargs):
    try:
        doc = frappe.new_doc("Query Parameters")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Query Parameters created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Query Parameters Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_query_parameters(name, **kwargs):
    try:
        if frappe.db.exists("Query Parameters", name):
            doc = frappe.get_doc("Query Parameters", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Query Parameters updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Query Parameters {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Query Parameters Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_query_parameters(name):
    try:
        if frappe.db.exists("Query Parameters", name):
            frappe.delete_doc("Query Parameters", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Query Parameters deleted successfully"}
        return {"status": "error", "message": f"Query Parameters {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Query Parameters Deletion Error")
        return {"status": "error", "message": str(e)}, 500
