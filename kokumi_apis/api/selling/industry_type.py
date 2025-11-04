import frappe


@frappe.whitelist()
def industry_type_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Industry Type",
        fields=["name", "industry"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Industry Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_industry_types(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Industry Type",
        fields=["name", "industry"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Industry Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_industry_type(name):
    try:
        if frappe.db.exists("Industry Type", name):
            doc = frappe.get_doc("Industry Type", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Industry Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Industry Type Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_industry_type(**kwargs):
    try:
        doc = frappe.new_doc("Industry Type")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Industry Type created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Industry Type Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_industry_type(name, **kwargs):
    try:
        if frappe.db.exists("Industry Type", name):
            doc = frappe.get_doc("Industry Type", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Industry Type updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Industry Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Industry Type Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_industry_type(name):
    try:
        if frappe.db.exists("Industry Type", name):
            frappe.delete_doc("Industry Type", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Industry Type deleted successfully"}
        return {"status": "error", "message": f"Industry Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Industry Type Deletion Error")
        return {"status": "error", "message": str(e)}, 500
