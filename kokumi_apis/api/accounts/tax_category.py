import frappe


@frappe.whitelist()
def tax_category_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Tax Category",
        fields=["name", "title"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Tax Category")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_tax_categories(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Tax Category",
        fields=["name", "title"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Tax Category")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_tax_category(name):
    try:
        if frappe.db.exists("Tax Category", name):
            doc = frappe.get_doc("Tax Category", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Tax Category {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Category Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_tax_category(**kwargs):
    try:
        doc = frappe.new_doc("Tax Category")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Tax Category created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Category Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_tax_category(name, **kwargs):
    try:
        if frappe.db.exists("Tax Category", name):
            doc = frappe.get_doc("Tax Category", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Tax Category updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Tax Category {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Category Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_tax_category(name):
    try:
        if frappe.db.exists("Tax Category", name):
            frappe.delete_doc("Tax Category", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Tax Category deleted successfully"}
        return {"status": "error", "message": f"Tax Category {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Category Deletion Error")
        return {"status": "error", "message": str(e)}, 500
