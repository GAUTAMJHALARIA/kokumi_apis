import frappe

@frappe.whitelist()
def variant_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    
    items = frappe.get_all(
        "Item",
        fields=["name", "item_name", "item_code"],
        start=start,
        page_length=page_length,
        order_by="item_name asc"
    )
    
    total_count = frappe.db.count("Item")
    
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def get_variant_item(name):
    doc = frappe.get_doc("Item", name)
    return doc.as_dict()

@frappe.whitelist()
def get_variant_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    
    items = frappe.get_all(
        "Item",
        fields=["name", "item_name", "item_code"],
        start=start,
        page_length=page_length,
        order_by="item_name asc"
    )
    
    total_count = frappe.db.count("Item")
    
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def create_variant_item(item_code, item_name, item_group, **kwargs):
    doc = frappe.get_doc({
        "doctype": "Item",
        "item_code": item_code,
        "item_name": item_name,
        "item_group": item_group,
        **kwargs
    })
    doc.insert()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def update_variant_item(name, **kwargs):
    doc = frappe.get_doc("Item", name)
    for key, value in kwargs.items():
        if value is not None:
            setattr(doc, key, value)
    doc.save()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def delete_variant_item(name):
    frappe.delete_doc("Item", name)
    frappe.db.commit()
    return {"status": "deleted", "name": name}
