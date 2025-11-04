import frappe


@frappe.whitelist()
def item_grp_dropdown(start=0, page_length=20):
    # Convert to integers (whitelist passes as strings from query params)
    start = int(start)
    page_length = int(page_length)
    
    items = frappe.get_all(
        "Item Group",
        filters={"is_group": 0},
        fields=["name", "item_group_name"],
        start=start,
        page_length=page_length,
        order_by="item_group_name asc"
    )
    
    # Get total count for pagination metadata
    total_count = frappe.db.count("Item Group", filters={"is_group": 0})
    
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def get_item_group(name):
    doc = frappe.get_doc("Item Group", name)
    return doc.as_dict()

@frappe.whitelist()
def get_item_groups(start=0, page_length=20):
    # Convert to integers (whitelist passes as strings from query params)
    start = int(start)
    page_length = int(page_length)
    
    items = frappe.get_all(
        "Item Group",
        filters={"is_group": 0},
        fields=["name", "item_group_name"],
        start=start,
        page_length=page_length,
        order_by="item_group_name asc"
    )
    
    # Get total count for pagination metadata
    total_count = frappe.db.count("Item Group", filters={"is_group": 0})
    
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }
# CRUD APIs for Item Group

@frappe.whitelist()
def create_item_group(item_group_name, parent_item_group=None, is_group=0):
    doc = frappe.get_doc({
        "doctype": "Item Group",
        "item_group_name": item_group_name,
        "parent_item_group": parent_item_group,
        "is_group": is_group
    })
    doc.insert()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def update_item_group(name, item_group_name=None, parent_item_group=None, is_group=None):
    doc = frappe.get_doc("Item Group", name)
    if item_group_name is not None:
        doc.item_group_name = item_group_name
    if parent_item_group is not None:
        doc.parent_item_group = parent_item_group
    if is_group is not None:
        doc.is_group = is_group
    doc.save()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def delete_item_group(name):
    frappe.delete_doc("Item Group", name)
    frappe.db.commit()
    return {"status": "deleted", "name": name}

