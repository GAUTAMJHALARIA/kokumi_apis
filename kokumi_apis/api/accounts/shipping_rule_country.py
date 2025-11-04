import frappe


@frappe.whitelist()
def shipping_rule_country_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Shipping Rule Country",
        fields=["name", "country"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Shipping Rule Country")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_shipping_rule_countries(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Shipping Rule Country",
        fields=["name", "country"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Shipping Rule Country")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_shipping_rule_country(name):
    try:
        if frappe.db.exists("Shipping Rule Country", name):
            doc = frappe.get_doc("Shipping Rule Country", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Shipping Rule Country {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Shipping Rule Country Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_shipping_rule_country(**kwargs):
    try:
        doc = frappe.new_doc("Shipping Rule Country")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Shipping Rule Country created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Shipping Rule Country Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_shipping_rule_country(name, **kwargs):
    try:
        if frappe.db.exists("Shipping Rule Country", name):
            doc = frappe.get_doc("Shipping Rule Country", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Shipping Rule Country updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Shipping Rule Country {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Shipping Rule Country Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_shipping_rule_country(name):
    try:
        if frappe.db.exists("Shipping Rule Country", name):
            frappe.delete_doc("Shipping Rule Country", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Shipping Rule Country deleted successfully"}
        return {"status": "error", "message": f"Shipping Rule Country {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Shipping Rule Country Deletion Error")
        return {"status": "error", "message": str(e)}, 500
