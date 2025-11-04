import frappe


@frappe.whitelist()
def pricing_rule_brand_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Pricing Rule Brand",
        fields=["name", "brand", "uom"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Pricing Rule Brand")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pricing_rule_brands(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Pricing Rule Brand",
        fields=["name", "brand", "uom"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Pricing Rule Brand")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pricing_rule_brand(name):
    try:
        if frappe.db.exists("Pricing Rule Brand", name):
            doc = frappe.get_doc("Pricing Rule Brand", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Pricing Rule Brand {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pricing Rule Brand Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_pricing_rule_brand(**kwargs):
    try:
        doc = frappe.new_doc("Pricing Rule Brand")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Pricing Rule Brand created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pricing Rule Brand Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_pricing_rule_brand(name, **kwargs):
    try:
        if frappe.db.exists("Pricing Rule Brand", name):
            doc = frappe.get_doc("Pricing Rule Brand", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Pricing Rule Brand updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Pricing Rule Brand {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pricing Rule Brand Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_pricing_rule_brand(name):
    try:
        if frappe.db.exists("Pricing Rule Brand", name):
            frappe.delete_doc("Pricing Rule Brand", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Pricing Rule Brand deleted successfully"}
        return {"status": "error", "message": f"Pricing Rule Brand {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Pricing Rule Brand Deletion Error")
        return {"status": "error", "message": str(e)}, 500
