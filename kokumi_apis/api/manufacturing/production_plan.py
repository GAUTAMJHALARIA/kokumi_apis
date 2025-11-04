import frappe
from frappe.utils import nowdate

@frappe.whitelist()
def get_production_plan_list(start=0, page_length=20, filters=None):
    """Get list of Production Plans with pagination and filtering"""
    start = int(start)
    page_length = int(page_length)
    
    if not filters:
        filters = {}
    
    plans = frappe.get_all(
        "Production Plan",
        fields=["name", "company", "status", "from_date", "to_date", "total_planned_qty", "total_produced_qty"],
        filters=filters,
        start=start,
        page_length=page_length,
        order_by="creation desc"
    )
    
    total_count = frappe.db.count("Production Plan", filters=filters)
    
    return {
        "data": plans,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def get_production_plan(name):
    """Get single Production Plan with all details"""
    doc = frappe.get_doc("Production Plan", name)
    return doc.as_dict()

@frappe.whitelist()
def create_production_plan(company, from_date=None, to_date=None, **kwargs):
    """Create a new Production Plan"""
    if not from_date:
        from_date = nowdate()
    
    doc = frappe.get_doc({
        "doctype": "Production Plan",
        "company": company,
        "from_date": from_date,
        "to_date": to_date,
        "status": "Draft",
        **kwargs
    })
    
    doc.insert()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def update_production_plan(name, **kwargs):
    """Update an existing Production Plan"""
    doc = frappe.get_doc("Production Plan", name)
    for key, value in kwargs.items():
        if value is not None:
            setattr(doc, key, value)
    doc.save()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def submit_production_plan(name):
    """Submit a Production Plan"""
    doc = frappe.get_doc("Production Plan", name)
    doc.submit()
    frappe.db.commit()
    return {"status": "submitted", "name": name}

@frappe.whitelist()
def get_production_plan_items(production_plan_name):
    """Get all items in a Production Plan"""
    items = frappe.get_all(
        "Production Plan Item",
        filters={"parent": production_plan_name},
        fields=["item_code", "item_name", "planned_qty", "produced_qty", "bom_no"],
        order_by="idx"
    )
    return items

@frappe.whitelist()
def get_work_orders(production_plan_name):
    """Get all Work Orders created from a Production Plan"""
    work_orders = frappe.get_all(
        "Work Order",
        filters={"production_plan": production_plan_name},
        fields=["name", "production_item", "qty", "produced_qty", "status"],
        order_by="creation"
    )
    return work_orders

@frappe.whitelist()
def create_work_orders_from_plan(production_plan_name):
    """Create Work Orders from a Production Plan"""
    doc = frappe.get_doc("Production Plan", production_plan_name)
    
    if doc.docstatus != 1:
        frappe.throw("Please submit the Production Plan first")
    
    # Create work orders
    doc.make_work_orders()
    frappe.db.commit()
    
    # Get the created work orders
    work_orders = get_work_orders(production_plan_name)
    
    return {
        "status": "success",
        "message": f"Created {len(work_orders)} work orders",
        "work_orders": work_orders
    }
