import frappe


@frappe.whitelist()
def shipping_rule_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Shipping Rule",
        fields=["name", "calculate_based_on"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Shipping Rule")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_shipping_rules(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Shipping Rule",
        fields=["name", "calculate_based_on"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Shipping Rule")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_shipping_rule(name):
    try:
        if frappe.db.exists("Shipping Rule", name):
            doc = frappe.get_doc("Shipping Rule", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Shipping Rule {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Shipping Rule Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_shipping_rule(**kwargs):
    try:
        doc = frappe.new_doc("Shipping Rule")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Shipping Rule created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Shipping Rule Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_shipping_rule(name, **kwargs):
    try:
        if frappe.db.exists("Shipping Rule", name):
            doc = frappe.get_doc("Shipping Rule", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Shipping Rule updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Shipping Rule {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Shipping Rule Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_shipping_rule(name):
    try:
        if frappe.db.exists("Shipping Rule", name):
            frappe.delete_doc("Shipping Rule", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Shipping Rule deleted successfully"}
        return {"status": "error", "message": f"Shipping Rule {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Shipping Rule Deletion Error")
        return {"status": "error", "message": str(e)}, 500
