import frappe


@frappe.whitelist()
def currency_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Currency",
        fields=["name", "enabled", "fraction", "fraction_units", "symbol"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Currency")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_currencies(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Currency",
        fields=["name", "enabled", "fraction", "fraction_units", "symbol", "number_format"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Currency")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_currency(name):
    try:
        if frappe.db.exists("Currency", name):
            doc = frappe.get_doc("Currency", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Currency {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Currency Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_currency(**kwargs):
    try:
        doc = frappe.new_doc("Currency")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Currency created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Currency Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_currency(name, **kwargs):
    try:
        if frappe.db.exists("Currency", name):
            doc = frappe.get_doc("Currency", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Currency updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Currency {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Currency Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_currency(name):
    try:
        if frappe.db.exists("Currency", name):
            frappe.delete_doc("Currency", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Currency deleted successfully"}
        return {"status": "error", "message": f"Currency {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Currency Deletion Error")
        return {"status": "error", "message": str(e)}, 500
