import frappe

@frappe.whitelist()
def purchase_order_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Order",
        fields=["name as id", "name"],
        start=start,
        page_length=page_length,
        order_by="creation desc"
    )
    total_count = frappe.db.count("Purchase Order")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }
@frappe.whitelist()
def get_purchase_orders(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Purchase Order",
        fields=["name", "supplier", "transaction_date", "status", "company"],
        start=start,
        page_length=page_length,
        order_by="transaction_date desc"
    )
    total_count = frappe.db.count("Purchase Order")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }


@frappe.whitelist()
def create_purchase_order(**kwargs):
    try:
        doc = frappe.new_doc("Purchase Order")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {
            "status": "success",
            "message": "Purchase Order created successfully",
            "data": doc.as_dict()
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Order Creation Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500

@frappe.whitelist()
def get_purchase_order(name):
    try:
        if frappe.db.exists("Purchase Order", name):
            doc = frappe.get_doc("Purchase Order", name)
            return {
                "status": "success",
                "data": doc.as_dict()
            }
        else:
            return {
                "status": "error",
                "message": f"Purchase Order {name} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Order Fetch Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500

@frappe.whitelist()
def update_purchase_order(name, **kwargs):
    try:
        if frappe.db.exists("Purchase Order", name):
            doc = frappe.get_doc("Purchase Order", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Purchase Order updated successfully",
                "data": doc.as_dict()
            }
        else:
            return {
                "status": "error",
                "message": f"Purchase Order {name} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Order Update Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500

@frappe.whitelist()
def delete_purchase_order(name):
    try:
        if frappe.db.exists("Purchase Order", name):
            frappe.delete_doc("Purchase Order", name, ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Purchase Order deleted successfully"
            }
        else:
            return {
                "status": "error",
                "message": f"Purchase Order {name} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Purchase Order Deletion Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500
