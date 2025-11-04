import frappe


@frappe.whitelist()
def purchase_taxes_and_charges_template_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Taxes and Charges Template",
        fields=["name", "is_default", "disabled", "company"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Purchase Taxes and Charges Template")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_purchase_taxes_and_charges_templates(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Taxes and Charges Template",
        fields=["name", "is_default", "disabled", "company"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Purchase Taxes and Charges Template")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_purchase_taxes_and_charges_template(name):
    try:
        if frappe.db.exists("Purchase Taxes and Charges Template", name):
            doc = frappe.get_doc("Purchase Taxes and Charges Template", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Purchase Taxes and Charges Template {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Taxes and Charges Template Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_purchase_taxes_and_charges_template(**kwargs):
    try:
        doc = frappe.new_doc("Purchase Taxes and Charges Template")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Purchase Taxes and Charges Template created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Taxes and Charges Template Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_purchase_taxes_and_charges_template(name, **kwargs):
    try:
        if frappe.db.exists("Purchase Taxes and Charges Template", name):
            doc = frappe.get_doc("Purchase Taxes and Charges Template", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Purchase Taxes and Charges Template updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Purchase Taxes and Charges Template {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Taxes and Charges Template Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_purchase_taxes_and_charges_template(name):
    try:
        if frappe.db.exists("Purchase Taxes and Charges Template", name):
            frappe.delete_doc("Purchase Taxes and Charges Template", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Purchase Taxes and Charges Template deleted successfully"}
        return {"status": "error", "message": f"Purchase Taxes and Charges Template {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Taxes and Charges Template Deletion Error")
        return {"status": "error", "message": str(e)}, 500
