import frappe

@frappe.whitelist()
def asset_category_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    
    categories = frappe.get_all(
        "Asset Category",
        fields=["name", "asset_category_name"],
        start=start,
        page_length=page_length,
        order_by="asset_category_name asc"
    )
    
    total_count = frappe.db.count("Asset Category")
    
    return {
        "data": categories,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def get_asset_category(name):
    doc = frappe.get_doc("Asset Category", name)
    return doc.as_dict()

@frappe.whitelist()
def get_asset_categories(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    
    categories = frappe.get_all(
        "Asset Category",
        fields=["name", "asset_category_name", "parent_asset_category"],
        start=start,
        page_length=page_length,
        order_by="asset_category_name asc"
    )
    
    total_count = frappe.db.count("Asset Category")
    
    return {
        "data": categories,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def create_asset_category(asset_category_name, **kwargs):
    doc = frappe.get_doc({
        "doctype": "Asset Category",
        "asset_category_name": asset_category_name,
        **kwargs
    })
    doc.insert()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def update_asset_category(name, **kwargs):
    doc = frappe.get_doc("Asset Category", name)
    for key, value in kwargs.items():
        if value is not None:
            setattr(doc, key, value)
    doc.save()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def delete_asset_category(name):
    frappe.delete_doc("Asset Category", name)
    frappe.db.commit()
    return {"status": "deleted", "name": name}
