import frappe


@frappe.whitelist()
def sales_person_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Sales Person",
        fields=["name", "sales_person_name", "parent_sales_person", "is_group"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Sales Person")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_sales_persons(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Sales Person",
        fields=["name", "sales_person_name", "parent_sales_person", "is_group"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Sales Person")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_sales_person(name):
    try:
        if frappe.db.exists("Sales Person", name):
            doc = frappe.get_doc("Sales Person", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Sales Person {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Person Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_sales_person(**kwargs):
    try:
        doc = frappe.new_doc("Sales Person")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Sales Person created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Person Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_sales_person(name, **kwargs):
    try:
        if frappe.db.exists("Sales Person", name):
            doc = frappe.get_doc("Sales Person", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Sales Person updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Sales Person {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Person Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_sales_person(name):
    try:
        if frappe.db.exists("Sales Person", name):
            frappe.delete_doc("Sales Person", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Sales Person deleted successfully"}
        return {"status": "error", "message": f"Sales Person {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Person Deletion Error")
        return {"status": "error", "message": str(e)}, 500
