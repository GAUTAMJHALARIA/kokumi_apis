import frappe
from frappe.utils import nowdate, getdate

@frappe.whitelist()
def get_work_order_list(start=0, page_length=20, filters=None):
    """Get list of Work Orders with pagination and filtering"""
    start = int(start)
    page_length = int(page_length)
    
    if not filters:
        filters = {}
    
    work_orders = frappe.get_all(
        "Work Order",
        fields=["name", "production_item", "item_name", "status", "qty", "produced_qty", "planned_start_date", "planned_end_date"],
        filters=filters,
        start=start,
        page_length=page_length,
        order_by="creation desc"
    )
    
    total_count = frappe.db.count("Work Order", filters=filters)
    
    return {
        "data": work_orders,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def get_work_order(name):
    """Get single Work Order with all details"""
    doc = frappe.get_doc("Work Order", name)
    return doc.as_dict()

@frappe.whitelist()
def create_work_order(production_item, qty, bom_no=None, planned_start_date=None, **kwargs):
    """Create a new Work Order"""
    if not planned_start_date:
        planned_start_date = nowdate()
    
    doc = frappe.get_doc({
        "doctype": "Work Order",
        "production_item": production_item,
        "qty": qty,
        "bom_no": bom_no,
        "planned_start_date": planned_start_date,
        "status": "Draft",
        **kwargs
    })
    
    doc.insert()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def update_work_order(name, **kwargs):
    """Update an existing Work Order"""
    doc = frappe.get_doc("Work Order", name)
    for key, value in kwargs.items():
        if value is not None:
            setattr(doc, key, value)
    doc.save()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def submit_work_order(name):
    """Submit a Work Order"""
    doc = frappe.get_doc("Work Order", name)
    doc.submit()
    frappe.db.commit()
    return {"status": "submitted", "name": name}

@frappe.whitelist()
def cancel_work_order(name):
    """Cancel a Work Order"""
    doc = frappe.get_doc("Work Order", name)
    doc.cancel()
    frappe.db.commit()
    return {"status": "cancelled", "name": name}

@frappe.whitelist()
def get_work_order_items(work_order_name):
    """Get all items in a Work Order"""
    items = frappe.get_all(
        "Work Order Item",
        filters={"parent": work_order_name},
        fields=["item_code", "item_name", "required_qty", "transferred_qty", "consumed_qty"],
        order_by="idx"
    )
    return items

@frappe.whitelist()
def get_work_order_operations(work_order_name):
    """Get all operations in a Work Order"""
    operations = frappe.get_all(
        "Work Order Operation",
        filters={"parent": work_order_name},
        fields=["operation", "workstation", "status", "completed_qty", "time_in_mins"],
        order_by="idx"
    )
    return operations

@frappe.whitelist()
def update_work_order_status(name, status):
    """Update Work Order status"""
    valid_statuses = ["Draft", "Submitted", "Stopped", "Not Started", "In Process", "Completed", "Cancelled"]
    if status not in valid_statuses:
        frappe.throw(f"Status must be one of: {', '.join(valid_statuses)}")
    
    doc = frappe.get_doc("Work Order", name)
    doc.status = status
    
    if status == "Completed":
        doc.db_set("actual_end_date", nowdate())
    
    doc.save()
    frappe.db.commit()
    return doc.as_dict()
