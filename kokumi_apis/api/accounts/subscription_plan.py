import frappe


@frappe.whitelist()
def subscription_plan_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Subscription Plan",
        fields=["name", "plan_name", "item", "cost", "billing_interval"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Subscription Plan")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_subscription_plans(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Subscription Plan",
        fields=["name", "plan_name", "item", "cost", "billing_interval"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Subscription Plan")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_subscription_plan(name):
    try:
        if frappe.db.exists("Subscription Plan", name):
            doc = frappe.get_doc("Subscription Plan", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Subscription Plan {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subscription Plan Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_subscription_plan(**kwargs):
    try:
        doc = frappe.new_doc("Subscription Plan")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Subscription Plan created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subscription Plan Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_subscription_plan(name, **kwargs):
    try:
        if frappe.db.exists("Subscription Plan", name):
            doc = frappe.get_doc("Subscription Plan", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Subscription Plan updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Subscription Plan {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subscription Plan Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_subscription_plan(name):
    try:
        if frappe.db.exists("Subscription Plan", name):
            frappe.delete_doc("Subscription Plan", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Subscription Plan deleted successfully"}
        return {"status": "error", "message": f"Subscription Plan {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subscription Plan Deletion Error")
        return {"status": "error", "message": str(e)}, 500
