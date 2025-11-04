import frappe


@frappe.whitelist()
def customer_credit_limit_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Customer Credit Limit",
        fields=["name", "credit_limit", "company", "bypass_credit_limit_check"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Customer Credit Limit")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_customer_credit_limits(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Customer Credit Limit",
        fields=["name", "credit_limit", "company", "bypass_credit_limit_check"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Customer Credit Limit")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_customer_credit_limit(name):
    try:
        if frappe.db.exists("Customer Credit Limit", name):
            doc = frappe.get_doc("Customer Credit Limit", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Customer Credit Limit {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Customer Credit Limit Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_customer_credit_limit(**kwargs):
    try:
        doc = frappe.new_doc("Customer Credit Limit")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Customer Credit Limit created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Customer Credit Limit Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_customer_credit_limit(name, **kwargs):
    try:
        if frappe.db.exists("Customer Credit Limit", name):
            doc = frappe.get_doc("Customer Credit Limit", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Customer Credit Limit updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Customer Credit Limit {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Customer Credit Limit Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_customer_credit_limit(name):
    try:
        if frappe.db.exists("Customer Credit Limit", name):
            frappe.delete_doc("Customer Credit Limit", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Customer Credit Limit deleted successfully"}
        return {"status": "error", "message": f"Customer Credit Limit {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Customer Credit Limit Deletion Error")
        return {"status": "error", "message": str(e)}, 500
