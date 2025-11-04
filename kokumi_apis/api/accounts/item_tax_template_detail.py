import frappe


@frappe.whitelist()
def item_tax_template_detail_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item Tax Template Detail",
        fields=["name", "tax_type", "tax_rate"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Item Tax Template Detail")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_item_tax_template_details(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item Tax Template Detail",
        fields=["name", "tax_type", "tax_rate"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Item Tax Template Detail")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_item_tax_template_detail(name):
    try:
        if frappe.db.exists("Item Tax Template Detail", name):
            doc = frappe.get_doc("Item Tax Template Detail", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Item Tax Template Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Tax Template Detail Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_item_tax_template_detail(**kwargs):
    try:
        doc = frappe.new_doc("Item Tax Template Detail")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Item Tax Template Detail created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Tax Template Detail Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_item_tax_template_detail(name, **kwargs):
    try:
        if frappe.db.exists("Item Tax Template Detail", name):
            doc = frappe.get_doc("Item Tax Template Detail", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Item Tax Template Detail updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Item Tax Template Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Tax Template Detail Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_item_tax_template_detail(name):
    try:
        if frappe.db.exists("Item Tax Template Detail", name):
            frappe.delete_doc("Item Tax Template Detail", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Item Tax Template Detail deleted successfully"}
        return {"status": "error", "message": f"Item Tax Template Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Tax Template Detail Deletion Error")
        return {"status": "error", "message": str(e)}, 500
