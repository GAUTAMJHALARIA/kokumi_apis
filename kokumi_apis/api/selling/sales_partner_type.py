import frappe


@frappe.whitelist()
def sales_partner_type_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Sales Partner Type",
        fields=["name", "sales_partner_type"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Sales Partner Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_sales_partner_types(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Sales Partner Type",
        fields=["name", "sales_partner_type"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Sales Partner Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_sales_partner_type(name):
    try:
        if frappe.db.exists("Sales Partner Type", name):
            doc = frappe.get_doc("Sales Partner Type", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Sales Partner Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Partner Type Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_sales_partner_type(**kwargs):
    try:
        doc = frappe.new_doc("Sales Partner Type")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Sales Partner Type created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Partner Type Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_sales_partner_type(name, **kwargs):
    try:
        if frappe.db.exists("Sales Partner Type", name):
            doc = frappe.get_doc("Sales Partner Type", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Sales Partner Type updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Sales Partner Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Partner Type Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_sales_partner_type(name):
    try:
        if frappe.db.exists("Sales Partner Type", name):
            frappe.delete_doc("Sales Partner Type", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Sales Partner Type deleted successfully"}
        return {"status": "error", "message": f"Sales Partner Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Partner Type Deletion Error")
        return {"status": "error", "message": str(e)}, 500
