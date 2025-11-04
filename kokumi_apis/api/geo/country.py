import frappe

@frappe.whitelist()
def country_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    
    countries = frappe.get_all(
        "Country",
        fields=["name", "country_name"],
        start=start,
        page_length=page_length,
        order_by="country_name asc"
    )
    
    total_count = frappe.db.count("Country")
    
    return {
        "data": countries,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def get_country(name):
    doc = frappe.get_doc("Country", name)
    return doc.as_dict()

@frappe.whitelist()
def get_countries(start=0, page_length=20, filters=None):
    start = int(start)
    page_length = int(page_length)
    
    if not filters:
        filters = {}
    
    countries = frappe.get_all(
        "Country",
        fields=["name", "country_name", "code", "date_format", "time_format", "time_zones"],
        filters=filters,
        start=start,
        page_length=page_length,
        order_by="country_name asc"
    )
    
    total_count = frappe.db.count("Country", filters=filters)
    
    return {
        "data": countries,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def create_country(country_name, **kwargs):
    doc = frappe.get_doc({
        "doctype": "Country",
        "country_name": country_name,
        **kwargs
    })
    doc.insert()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def update_country(name, **kwargs):
    doc = frappe.get_doc("Country", name)
    for key, value in kwargs.items():
        if value is not None:
            setattr(doc, key, value)
    doc.save()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def delete_country(name):
    frappe.delete_doc("Country", name)
    frappe.db.commit()
    return {"status": "deleted", "name": name}
