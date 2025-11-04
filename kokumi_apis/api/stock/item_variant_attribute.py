import frappe


@frappe.whitelist()
def item_variant_attribute_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item Variant Attribute",
        fields=["name", "attribute", "attribute_value"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Item Variant Attribute")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_item_variant_attributes(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item Variant Attribute",
        fields=["name", "attribute", "attribute_value"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Item Variant Attribute")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_item_variant_attribute(name):
    try:
        if frappe.db.exists("Item Variant Attribute", name):
            doc = frappe.get_doc("Item Variant Attribute", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Item Variant Attribute {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Variant Attribute Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_item_variant_attribute(**kwargs):
    try:
        doc = frappe.new_doc("Item Variant Attribute")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Item Variant Attribute created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Variant Attribute Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_item_variant_attribute(name, **kwargs):
    try:
        if frappe.db.exists("Item Variant Attribute", name):
            doc = frappe.get_doc("Item Variant Attribute", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Item Variant Attribute updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Item Variant Attribute {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Variant Attribute Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_item_variant_attribute(name):
    try:
        if frappe.db.exists("Item Variant Attribute", name):
            frappe.delete_doc("Item Variant Attribute", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Item Variant Attribute deleted successfully"}
        return {"status": "error", "message": f"Item Variant Attribute {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Variant Attribute Deletion Error")
        return {"status": "error", "message": str(e)}, 500
