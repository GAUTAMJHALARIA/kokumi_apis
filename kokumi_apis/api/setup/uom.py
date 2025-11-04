import frappe

@frappe.whitelist()
def uom_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    
    uoms = frappe.get_all(
        "UOM",
        fields=["name", "uom_name"],
        start=start,
        page_length=page_length,
        order_by="uom_name asc"
    )
    
    total_count = frappe.db.count("UOM")
    
    return {
        "data": uoms,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def get_uom(name):
    doc = frappe.get_doc("UOM", name)
    return doc.as_dict()

@frappe.whitelist()
def get_uoms(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    
    uoms = frappe.get_all(
        "UOM",
        fields=["name", "uom_name"],
        start=start,
        page_length=page_length,
        order_by="uom_name asc"
    )
    
    total_count = frappe.db.count("UOM")
    
    return {
        "data": uoms,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def create_uom(uom_name, must_be_whole_number=0, **kwargs):
    doc = frappe.get_doc({
        "doctype": "UOM",
        "uom_name": uom_name,
        "must_be_whole_number": must_be_whole_number,
        **kwargs
    })
    doc.insert()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def update_uom(name, **kwargs):
    doc = frappe.get_doc("UOM", name)
    for key, value in kwargs.items():
        if value is not None:
            setattr(doc, key, value)
    doc.save()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def delete_uom(name):
    frappe.delete_doc("UOM", name)
    frappe.db.commit()
    return {"status": "deleted", "name": name}
