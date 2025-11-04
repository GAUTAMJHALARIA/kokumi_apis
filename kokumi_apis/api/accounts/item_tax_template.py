import frappe


@frappe.whitelist()
def item_tax_template_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item Tax Template",
        fields=["name", "title", "company"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Item Tax Template")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_item_tax_templates(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item Tax Template",
        fields=["name", "title", "company"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Item Tax Template")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_item_tax_template(name):
    try:
        if frappe.db.exists("Item Tax Template", name):
            doc = frappe.get_doc("Item Tax Template", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Item Tax Template {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Tax Template Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_item_tax_template(**kwargs):
    try:
        doc = frappe.new_doc("Item Tax Template")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Item Tax Template created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Tax Template Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_item_tax_template(name, **kwargs):
    try:
        if frappe.db.exists("Item Tax Template", name):
            doc = frappe.get_doc("Item Tax Template", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Item Tax Template updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Item Tax Template {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Tax Template Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_item_tax_template(name):
    try:
        if frappe.db.exists("Item Tax Template", name):
            frappe.delete_doc("Item Tax Template", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Item Tax Template deleted successfully"}
        return {"status": "error", "message": f"Item Tax Template {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Tax Template Deletion Error")
        return {"status": "error", "message": str(e)}, 500
