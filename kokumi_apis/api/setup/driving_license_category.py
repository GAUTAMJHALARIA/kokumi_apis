import frappe


@frappe.whitelist()
def driving_license_category_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Driving License Category",
        fields=["name", "class", "description", "issuing_date", "expiry_date"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Driving License Category")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_driving_license_categories(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Driving License Category",
        fields=["name", "class", "description", "issuing_date", "expiry_date"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Driving License Category")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_driving_license_category(name):
    try:
        if frappe.db.exists("Driving License Category", name):
            doc = frappe.get_doc("Driving License Category", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Driving License Category {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Driving License Category Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_driving_license_category(**kwargs):
    try:
        doc = frappe.new_doc("Driving License Category")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Driving License Category created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Driving License Category Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_driving_license_category(name, **kwargs):
    try:
        if frappe.db.exists("Driving License Category", name):
            doc = frappe.get_doc("Driving License Category", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Driving License Category updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Driving License Category {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Driving License Category Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_driving_license_category(name):
    try:
        if frappe.db.exists("Driving License Category", name):
            frappe.delete_doc("Driving License Category", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Driving License Category deleted successfully"}
        return {"status": "error", "message": f"Driving License Category {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Driving License Category Deletion Error")
        return {"status": "error", "message": str(e)}, 500
