import frappe


@frappe.whitelist()
def pricing_rule_detail_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Pricing Rule Detail",
        fields=["name", "pricing_rule", "item_code"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Pricing Rule Detail")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pricing_rule_details(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Pricing Rule Detail",
        fields=["name", "pricing_rule", "item_code"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Pricing Rule Detail")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pricing_rule_detail(name):
    try:
        if frappe.db.exists("Pricing Rule Detail", name):
            doc = frappe.get_doc("Pricing Rule Detail", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Pricing Rule Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pricing Rule Detail Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_pricing_rule_detail(**kwargs):
    try:
        doc = frappe.new_doc("Pricing Rule Detail")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Pricing Rule Detail created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pricing Rule Detail Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_pricing_rule_detail(name, **kwargs):
    try:
        if frappe.db.exists("Pricing Rule Detail", name):
            doc = frappe.get_doc("Pricing Rule Detail", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Pricing Rule Detail updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Pricing Rule Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pricing Rule Detail Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_pricing_rule_detail(name):
    try:
        if frappe.db.exists("Pricing Rule Detail", name):
            frappe.delete_doc("Pricing Rule Detail", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Pricing Rule Detail deleted successfully"}
        return {"status": "error", "message": f"Pricing Rule Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pricing Rule Detail Deletion Error")
        return {"status": "error", "message": str(e)}, 500
