import frappe

@frappe.whitelist()
def brand_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    
    brands = frappe.get_all(
        "Brand",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="name asc"
    )
    
    total_count = frappe.db.count("Brand")
    
    return {
        "data": brands,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def get_brand(name):
    doc = frappe.get_doc("Brand", name)
    return doc.as_dict()

@frappe.whitelist()
def get_brands(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    
    brands = frappe.get_all(
        "Brand",
        fields=["name", "description", "website", "image"],
        start=start,
        page_length=page_length,
        order_by="name asc"
    )
    
    total_count = frappe.db.count("Brand")
    
    return {
        "data": brands,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def create_brand(brand_name, **kwargs):
    doc = frappe.get_doc({
        "doctype": "Brand",
        "brand_name": brand_name,
        **kwargs
    })
    doc.insert()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def update_brand(name, **kwargs):
    doc = frappe.get_doc("Brand", name)
    for key, value in kwargs.items():
        if value is not None:
            setattr(doc, key, value)
    doc.save()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def delete_brand(name):
    frappe.delete_doc("Brand", name)
    frappe.db.commit()
    return {"status": "deleted", "name": name}
