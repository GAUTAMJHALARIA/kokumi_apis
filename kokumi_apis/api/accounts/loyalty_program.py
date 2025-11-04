import frappe


@frappe.whitelist()
def loyalty_program_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Loyalty Program",
        fields=["name", "loyalty_program_name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Loyalty Program")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_loyalty_programs(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Loyalty Program",
        fields=["name", "loyalty_program_name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Loyalty Program")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_loyalty_program(name):
    try:
        if frappe.db.exists("Loyalty Program", name):
            doc = frappe.get_doc("Loyalty Program", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Loyalty Program {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Loyalty Program Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_loyalty_program(**kwargs):
    try:
        doc = frappe.new_doc("Loyalty Program")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Loyalty Program created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Loyalty Program Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_loyalty_program(name, **kwargs):
    try:
        if frappe.db.exists("Loyalty Program", name):
            doc = frappe.get_doc("Loyalty Program", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Loyalty Program updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Loyalty Program {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Loyalty Program Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_loyalty_program(name):
    try:
        if frappe.db.exists("Loyalty Program", name):
            frappe.delete_doc("Loyalty Program", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Loyalty Program deleted successfully"}
        return {"status": "error", "message": f"Loyalty Program {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Loyalty Program Deletion Error")
        return {"status": "error", "message": str(e)}, 500
