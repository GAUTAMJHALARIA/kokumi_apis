import frappe


@frappe.whitelist()
def price_list_country_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Price List Country",
        fields=["name", "country"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Price List Country")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_price_list_countries(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Price List Country",
        fields=["name", "country"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Price List Country")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_price_list_country(name):
    try:
        if frappe.db.exists("Price List Country", name):
            doc = frappe.get_doc("Price List Country", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Price List Country {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Price List Country Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_price_list_country(**kwargs):
    try:
        doc = frappe.new_doc("Price List Country")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Price List Country created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Price List Country Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_price_list_country(name, **kwargs):
    try:
        if frappe.db.exists("Price List Country", name):
            doc = frappe.get_doc("Price List Country", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Price List Country updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Price List Country {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Price List Country Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_price_list_country(name):
    try:
        if frappe.db.exists("Price List Country", name):
            frappe.delete_doc("Price List Country", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Price List Country deleted successfully"}
        return {"status": "error", "message": f"Price List Country {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Price List Country Deletion Error")
        return {"status": "error", "message": str(e)}, 500
