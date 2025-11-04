import frappe


@frappe.whitelist()
def payment_gateway_account_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Payment Gateway Account",
        fields=["name", "payment_gateway", "payment_account", "company"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Payment Gateway Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_payment_gateway_accounts(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Payment Gateway Account",
        fields=["name", "payment_gateway", "payment_account", "company"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Payment Gateway Account")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_payment_gateway_account(name):
    try:
        if frappe.db.exists("Payment Gateway Account", name):
            doc = frappe.get_doc("Payment Gateway Account", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Payment Gateway Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Gateway Account Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_payment_gateway_account(**kwargs):
    try:
        doc = frappe.new_doc("Payment Gateway Account")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Payment Gateway Account created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Gateway Account Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_payment_gateway_account(name, **kwargs):
    try:
        if frappe.db.exists("Payment Gateway Account", name):
            doc = frappe.get_doc("Payment Gateway Account", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Payment Gateway Account updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Payment Gateway Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Gateway Account Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_payment_gateway_account(name):
    try:
        if frappe.db.exists("Payment Gateway Account", name):
            frappe.delete_doc("Payment Gateway Account", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Payment Gateway Account deleted successfully"}
        return {"status": "error", "message": f"Payment Gateway Account {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Payment Gateway Account Deletion Error")
        return {"status": "error", "message": str(e)}, 500
