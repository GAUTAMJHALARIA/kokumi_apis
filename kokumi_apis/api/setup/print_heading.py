import frappe


@frappe.whitelist()
def print_heading_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Print Heading",
        fields=["name", "print_heading", "description"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Print Heading")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_print_headings(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Print Heading",
        fields=["name", "print_heading", "description"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Print Heading")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_print_heading(name):
    try:
        if frappe.db.exists("Print Heading", name):
            doc = frappe.get_doc("Print Heading", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Print Heading {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Print Heading Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_print_heading(**kwargs):
    try:
        doc = frappe.new_doc("Print Heading")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Print Heading created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Print Heading Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_print_heading(name, **kwargs):
    try:
        if frappe.db.exists("Print Heading", name):
            doc = frappe.get_doc("Print Heading", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Print Heading updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Print Heading {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Print Heading Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_print_heading(name):
    try:
        if frappe.db.exists("Print Heading", name):
            frappe.delete_doc("Print Heading", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Print Heading deleted successfully"}
        return {"status": "error", "message": f"Print Heading {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Print Heading Deletion Error")
        return {"status": "error", "message": str(e)}, 500
