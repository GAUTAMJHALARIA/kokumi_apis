import frappe


@frappe.whitelist()
def pricing_rule_item_group_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Pricing Rule Item Group",
        fields=["name", "item_group", "uom"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Pricing Rule Item Group")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pricing_rule_item_groups(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Pricing Rule Item Group",
        fields=["name", "item_group", "uom"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Pricing Rule Item Group")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pricing_rule_item_group(name):
    try:
        if frappe.db.exists("Pricing Rule Item Group", name):
            doc = frappe.get_doc("Pricing Rule Item Group", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Pricing Rule Item Group {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pricing Rule Item Group Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_pricing_rule_item_group(**kwargs):
    try:
        doc = frappe.new_doc("Pricing Rule Item Group")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Pricing Rule Item Group created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pricing Rule Item Group Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_pricing_rule_item_group(name, **kwargs):
    try:
        if frappe.db.exists("Pricing Rule Item Group", name):
            doc = frappe.get_doc("Pricing Rule Item Group", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Pricing Rule Item Group updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Pricing Rule Item Group {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pricing Rule Item Group Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_pricing_rule_item_group(name):
    try:
        if frappe.db.exists("Pricing Rule Item Group", name):
            frappe.delete_doc("Pricing Rule Item Group", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Pricing Rule Item Group deleted successfully"}
        return {"status": "error", "message": f"Pricing Rule Item Group {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pricing Rule Item Group Deletion Error")
        return {"status": "error", "message": str(e)}, 500
