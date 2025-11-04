import frappe

@frappe.whitelist()
def customer_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    
    customers = frappe.get_all(
        "Customer",
        fields=["name", "customer_name", "customer_group", "territory"],
        start=start,
        page_length=page_length,
        order_by="customer_name asc"
    )
    
    total_count = frappe.db.count("Customer")
    
    return {
        "data": customers,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def get_customer(name):
    doc = frappe.get_doc("Customer", name)
    return doc.as_dict()

@frappe.whitelist()
def get_customers(start=0, page_length=20, filters=None):
    start = int(start)
    page_length = int(page_length)
    
    if not filters:
        filters = {}
    
    customers = frappe.get_all(
        "Customer",
        fields=["name", "customer_name", "customer_group", "territory", "customer_type", "tax_id", "tax_category"],
        filters=filters,
        start=start,
        page_length=page_length,
        order_by="customer_name asc"
    )
    
    total_count = frappe.db.count("Customer", filters=filters)
    
    return {
        "data": customers,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def create_customer(customer_name, customer_type, customer_group, territory, **kwargs):
    doc = frappe.get_doc({
        "doctype": "Customer",
        "customer_name": customer_name,
        "customer_type": customer_type,
        "customer_group": customer_group,
        "territory": territory,
        **kwargs
    })
    doc.insert()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def update_customer(name, **kwargs):
    doc = frappe.get_doc("Customer", name)
    for key, value in kwargs.items():
        if value is not None:
            setattr(doc, key, value)
    doc.save()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def delete_customer(name):
    frappe.delete_doc("Customer", name)
    frappe.db.commit()
    return {"status": "deleted", "name": name}
