import frappe


@frappe.whitelist()
def subscription_plan_detail_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Subscription Plan Detail",
        fields=["name", "qty", "plan"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Subscription Plan Detail")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_subscription_plan_details(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Subscription Plan Detail",
        fields=["name", "qty", "plan"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Subscription Plan Detail")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_subscription_plan_detail(name):
    try:
        if frappe.db.exists("Subscription Plan Detail", name):
            doc = frappe.get_doc("Subscription Plan Detail", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Subscription Plan Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subscription Plan Detail Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_subscription_plan_detail(**kwargs):
    try:
        doc = frappe.new_doc("Subscription Plan Detail")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Subscription Plan Detail created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subscription Plan Detail Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_subscription_plan_detail(name, **kwargs):
    try:
        if frappe.db.exists("Subscription Plan Detail", name):
            doc = frappe.get_doc("Subscription Plan Detail", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Subscription Plan Detail updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Subscription Plan Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subscription Plan Detail Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_subscription_plan_detail(name):
    try:
        if frappe.db.exists("Subscription Plan Detail", name):
            frappe.delete_doc("Subscription Plan Detail", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Subscription Plan Detail deleted successfully"}
        return {"status": "error", "message": f"Subscription Plan Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Subscription Plan Detail Deletion Error")
        return {"status": "error", "message": str(e)}, 500
