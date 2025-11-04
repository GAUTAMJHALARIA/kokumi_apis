import frappe


@frappe.whitelist()
def purchase_taxes_and_charges_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Taxes and Charges",
        fields=["name", "charge_type", "account_head", "rate", "tax_amount"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Purchase Taxes and Charges")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_purchase_taxes_and_chargeses(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Taxes and Charges",
        fields=["name", "charge_type", "account_head", "rate", "tax_amount", "total"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Purchase Taxes and Charges")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_purchase_taxes_and_charges(name):
    try:
        if frappe.db.exists("Purchase Taxes and Charges", name):
            doc = frappe.get_doc("Purchase Taxes and Charges", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Purchase Taxes and Charges {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Taxes and Charges Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_purchase_taxes_and_charges(**kwargs):
    try:
        doc = frappe.new_doc("Purchase Taxes and Charges")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Purchase Taxes and Charges created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Taxes and Charges Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_purchase_taxes_and_charges(name, **kwargs):
    try:
        if frappe.db.exists("Purchase Taxes and Charges", name):
            doc = frappe.get_doc("Purchase Taxes and Charges", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Purchase Taxes and Charges updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Purchase Taxes and Charges {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Taxes and Charges Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_purchase_taxes_and_charges(name):
    try:
        if frappe.db.exists("Purchase Taxes and Charges", name):
            frappe.delete_doc("Purchase Taxes and Charges", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Purchase Taxes and Charges deleted successfully"}
        return {"status": "error", "message": f"Purchase Taxes and Charges {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Taxes and Charges Deletion Error")
        return {"status": "error", "message": str(e)}, 500
