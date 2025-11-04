import frappe


@frappe.whitelist()
def work_order_operation_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Work Order Operation",
        fields=["name", "operation", "bom", "completed_qty", "workstation"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Work Order Operation")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_work_order_operations(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Work Order Operation",
        fields=["name", "operation", "bom", "completed_qty", "workstation", "time_in_mins", "process_loss_qty"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Work Order Operation")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_work_order_operation(name):
    try:
        if frappe.db.exists("Work Order Operation", name):
            doc = frappe.get_doc("Work Order Operation", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Work Order Operation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Work Order Operation Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_work_order_operation(**kwargs):
    try:
        doc = frappe.new_doc("Work Order Operation")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Work Order Operation created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Work Order Operation Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_work_order_operation(name, **kwargs):
    try:
        if frappe.db.exists("Work Order Operation", name):
            doc = frappe.get_doc("Work Order Operation", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Work Order Operation updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Work Order Operation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Work Order Operation Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_work_order_operation(name):
    try:
        if frappe.db.exists("Work Order Operation", name):
            frappe.delete_doc("Work Order Operation", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Work Order Operation deleted successfully"}
        return {"status": "error", "message": f"Work Order Operation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Work Order Operation Deletion Error")
        return {"status": "error", "message": str(e)}, 500
