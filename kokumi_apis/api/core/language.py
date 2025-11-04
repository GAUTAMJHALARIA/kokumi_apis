import frappe


@frappe.whitelist()
def language_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Language",
        fields=["name", "language_code", "language_name", "flag"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Language")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_languages(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Language",
        fields=["name", "language_code", "language_name", "flag"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Language")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_language(name):
    try:
        if frappe.db.exists("Language", name):
            doc = frappe.get_doc("Language", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Language {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Language Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_language(**kwargs):
    try:
        doc = frappe.new_doc("Language")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Language created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Language Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_language(name, **kwargs):
    try:
        if frappe.db.exists("Language", name):
            doc = frappe.get_doc("Language", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Language updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Language {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Language Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_language(name):
    try:
        if frappe.db.exists("Language", name):
            frappe.delete_doc("Language", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Language deleted successfully"}
        return {"status": "error", "message": f"Language {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Language Deletion Error")
        return {"status": "error", "message": str(e)}, 500
