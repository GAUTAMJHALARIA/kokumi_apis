import frappe


@frappe.whitelist()
def sales_partner_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Sales Partner",
        fields=["name", "partner_type", "territory"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Sales Partner")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_sales_partners(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Sales Partner",
        fields=["name", "partner_type", "territory"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Sales Partner")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_sales_partner(name):
    try:
        if frappe.db.exists("Sales Partner", name):
            doc = frappe.get_doc("Sales Partner", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Sales Partner {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Partner Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_sales_partner(**kwargs):
    try:
        doc = frappe.new_doc("Sales Partner")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Sales Partner created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Partner Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_sales_partner(name, **kwargs):
    try:
        if frappe.db.exists("Sales Partner", name):
            doc = frappe.get_doc("Sales Partner", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Sales Partner updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Sales Partner {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Partner Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_sales_partner(name):
    try:
        if frappe.db.exists("Sales Partner", name):
            frappe.delete_doc("Sales Partner", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Sales Partner deleted successfully"}
        return {"status": "error", "message": f"Sales Partner {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Partner Deletion Error")
        return {"status": "error", "message": str(e)}, 500
