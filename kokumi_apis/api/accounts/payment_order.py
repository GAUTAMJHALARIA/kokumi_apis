import frappe


@frappe.whitelist()
def payment_order_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Payment Order",
        fields=["name", "party", "posting_date", "company_bank"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Payment Order")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_payment_orders(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Payment Order",
        fields=["name", "party", "posting_date", "company_bank"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Payment Order")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_payment_order(name):
    try:
        if frappe.db.exists("Payment Order", name):
            doc = frappe.get_doc("Payment Order", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Payment Order {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Order Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_payment_order(**kwargs):
    try:
        doc = frappe.new_doc("Payment Order")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Payment Order created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Order Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_payment_order(name, **kwargs):
    try:
        if frappe.db.exists("Payment Order", name):
            doc = frappe.get_doc("Payment Order", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Payment Order updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Payment Order {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Order Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_payment_order(name):
    try:
        if frappe.db.exists("Payment Order", name):
            frappe.delete_doc("Payment Order", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Payment Order deleted successfully"}
        return {"status": "error", "message": f"Payment Order {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Order Deletion Error")
        return {"status": "error", "message": str(e)}, 500
