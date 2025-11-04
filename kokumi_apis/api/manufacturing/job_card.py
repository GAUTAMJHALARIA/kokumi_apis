import frappe
from frappe.utils import now_datetime

@frappe.whitelist()
def get_job_card_list(start=0, page_length=20, filters=None):
    """Get list of Job Cards with pagination and filtering"""
    start = int(start)
    page_length = int(page_length)
    
    if not filters:
        filters = {}
    
    job_cards = frappe.get_all(
        "Job Card",
        fields=["name", "work_order", "production_item", "item_name", "status", "for_quantity", "workstation"],
        filters=filters,
        start=start,
        page_length=page_length,
        order_by="creation desc"
    )
    
    total_count = frappe.db.count("Job Card", filters=filters)
    
    return {
        "data": job_cards,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def get_job_card(name):
    """Get single Job Card with all details"""
    doc = frappe.get_doc("Job Card", name)
    return doc.as_dict()

@frappe.whitelist()
def create_job_card(work_order, operation, workstation, for_quantity, **kwargs):
    """Create a new Job Card"""
    work_order_doc = frappe.get_doc("Work Order", work_order)
    
    # Get operation details from BOM
    operation_doc = frappe.get_doc("Operation", operation)
    
    doc = frappe.get_doc({
        "doctype": "Job Card",
        "work_order": work_order,
        "operation": operation,
        "workstation": workstation,
        "for_quantity": for_quantity,
        "production_item": work_order_doc.production_item,
        "item_name": work_order_doc.item_name,
        "bom_no": work_order_doc.bom_no,
        "company": work_order_doc.company,
        "status": "Open",
        **kwargs
    })
    
    doc.insert()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def update_job_card(name, **kwargs):
    """Update an existing Job Card"""
    doc = frappe.get_doc("Job Card", name)
    for key, value in kwargs.items():
        if value is not None:
            setattr(doc, key, value)
    doc.save()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def start_job_card(name):
    """Start a Job Card"""
    doc = frappe.get_doc("Job Card", name)
    doc.time_logs = []  # Clear existing time logs
    doc.append("time_logs", {
        "from_time": now_datetime(),
        "completed_qty": 0,
        "operation": doc.operation,
        "workstation": doc.workstation
    })
    doc.status = "Work In Progress"
    doc.save()
    frappe.db.commit()
    return doc.as_dict()

@frappe.whitelist()
def complete_job_card(name, completed_qty):
    """Complete a Job Card"""
    doc = frappe.get_doc("Job Card", name)
    
    if not doc.time_logs:
        frappe.throw("Please start the job card first")
    
    # Update the last time log
    last_log = doc.time_logs[-1]
    last_log.to_time = now_datetime()
    last_log.completed_qty = completed_qty
    
    # Calculate time difference in minutes
    time_diff = (last_log.to_time - last_log.from_time).total_seconds() / 60
    last_log.time_in_mins = time_diff
    
    doc.status = "Completed"
    doc.completed_qty = completed_qty
    doc.save()
    
    # Update Work Order if all operations are completed
    update_work_order_status(doc.work_order)
    
    frappe.db.commit()
    return doc.as_dict()

def update_work_order_status(work_order_name):
    """Check and update Work Order status based on Job Cards"""
    work_order = frappe.get_doc("Work Order", work_order_name)
    
    # Get all job cards for this work order
    job_cards = frappe.get_all(
        "Job Card",
        filters={"work_order": work_order_name},
        fields=["status"]
    )
    
    if not job_cards:
        return
    
    # Check if all job cards are completed
    all_completed = all(job_card.status == "Completed" for job_card in job_cards)
    
    if all_completed and work_order.status != "Completed":
        work_order.status = "Completed"
        work_order.save()
        frappe.db.commit()

@frappe.whitelist()
def get_job_card_time_logs(job_card_name):
    """Get time logs for a Job Card"""
    time_logs = frappe.get_all(
        "Job Card Time Log",
        filters={"parent": job_card_name},
        fields=["from_time", "to_time", "time_in_mins", "completed_qty", "operation", "workstation"]
    )
    return time_logs

@frappe.whitelist()
def get_operation_time_logs(work_order, operation):
    """Get time logs for a specific operation in a work order"""
    job_cards = frappe.get_all(
        "Job Card",
        filters={
            "work_order": work_order,
            "operation": operation,
            "docstatus": ["!=", 2]  # Not cancelled
        },
        fields=["name"]
    )
    
    all_time_logs = []
    for job_card in job_cards:
        time_logs = get_job_card_time_logs(job_card.name)
        all_time_logs.extend(time_logs)
    
    return all_time_logs
