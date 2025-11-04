import frappe


@frappe.whitelist()
def auto_repeat_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Auto Repeat",
        fields=["name", "reference_doctype", "start_date", "end_date", "frequency"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Auto Repeat")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_auto_repeats(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Auto Repeat",
        fields=["name", "reference_doctype", "start_date", "end_date", "frequency", "status"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Auto Repeat")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_auto_repeat(name):
    try:
        if frappe.db.exists("Auto Repeat", name):
            doc = frappe.get_doc("Auto Repeat", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Auto Repeat {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Auto Repeat Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_auto_repeat(**kwargs):
    try:
        doc = frappe.new_doc("Auto Repeat")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Auto Repeat created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Auto Repeat Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_auto_repeat(name, **kwargs):
    try:
        if frappe.db.exists("Auto Repeat", name):
            doc = frappe.get_doc("Auto Repeat", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Auto Repeat updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Auto Repeat {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Auto Repeat Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_auto_repeat(name):
    try:
        if frappe.db.exists("Auto Repeat", name):
            frappe.delete_doc("Auto Repeat", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Auto Repeat deleted successfully"}
        return {"status": "error", "message": f"Auto Repeat {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Auto Repeat Deletion Error")
        return {"status": "error", "message": str(e)}, 500
