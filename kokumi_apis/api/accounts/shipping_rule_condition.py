import frappe


@frappe.whitelist()
def shipping_rule_condition_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Shipping Rule Condition",
        fields=["name", "from_value", "to_value", "shipping_amount"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Shipping Rule Condition")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_shipping_rule_conditions(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Shipping Rule Condition",
        fields=["name", "from_value", "to_value", "shipping_amount"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Shipping Rule Condition")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_shipping_rule_condition(name):
    try:
        if frappe.db.exists("Shipping Rule Condition", name):
            doc = frappe.get_doc("Shipping Rule Condition", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Shipping Rule Condition {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Shipping Rule Condition Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_shipping_rule_condition(**kwargs):
    try:
        doc = frappe.new_doc("Shipping Rule Condition")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Shipping Rule Condition created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Shipping Rule Condition Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_shipping_rule_condition(name, **kwargs):
    try:
        if frappe.db.exists("Shipping Rule Condition", name):
            doc = frappe.get_doc("Shipping Rule Condition", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Shipping Rule Condition updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Shipping Rule Condition {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Shipping Rule Condition Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_shipping_rule_condition(name):
    try:
        if frappe.db.exists("Shipping Rule Condition", name):
            frappe.delete_doc("Shipping Rule Condition", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Shipping Rule Condition deleted successfully"}
        return {"status": "error", "message": f"Shipping Rule Condition {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Shipping Rule Condition Deletion Error")
        return {"status": "error", "message": str(e)}, 500
