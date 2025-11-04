import frappe


@frappe.whitelist()
def pricing_rule_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Pricing Rule",
        fields=["name", "apply_on"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Pricing Rule")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pricing_rules(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Pricing Rule",
        fields=["name", "apply_on"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Pricing Rule")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pricing_rule(name):
    try:
        if frappe.db.exists("Pricing Rule", name):
            doc = frappe.get_doc("Pricing Rule", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Pricing Rule {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pricing Rule Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_pricing_rule(**kwargs):
    try:
        doc = frappe.new_doc("Pricing Rule")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Pricing Rule created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pricing Rule Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_pricing_rule(name, **kwargs):
    try:
        if frappe.db.exists("Pricing Rule", name):
            doc = frappe.get_doc("Pricing Rule", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Pricing Rule updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Pricing Rule {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pricing Rule Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_pricing_rule(name):
    try:
        if frappe.db.exists("Pricing Rule", name):
            frappe.delete_doc("Pricing Rule", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Pricing Rule deleted successfully"}
        return {"status": "error", "message": f"Pricing Rule {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pricing Rule Deletion Error")
        return {"status": "error", "message": str(e)}, 500
