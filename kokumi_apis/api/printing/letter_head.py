import frappe


@frappe.whitelist()
def letter_head_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Letter Head",
        fields=["name", "letter_head_name", "is_default", "disabled"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Letter Head")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_letter_heads(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Letter Head",
        fields=[
            "name",
            "letter_head_name",
            "source",
            "footer_source",
            "is_default",
            "disabled",
        ],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Letter Head")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_letter_head(name):
    try:
        if frappe.db.exists("Letter Head", name):
            doc = frappe.get_doc("Letter Head", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Letter Head {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Letter Head Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_letter_head(**kwargs):
    try:
        doc = frappe.new_doc("Letter Head")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {
            "status": "success",
            "message": "Letter Head created successfully",
            "data": doc.as_dict(),
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Letter Head Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_letter_head(name, **kwargs):
    try:
        if frappe.db.exists("Letter Head", name):
            doc = frappe.get_doc("Letter Head", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Letter Head updated successfully",
                "data": doc.as_dict(),
            }
        return {"status": "error", "message": f"Letter Head {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Letter Head Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_letter_head(name):
    try:
        if frappe.db.exists("Letter Head", name):
            frappe.delete_doc("Letter Head", name, ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Letter Head deleted successfully",
            }
        return {"status": "error", "message": f"Letter Head {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Letter Head Deletion Error")
        return {"status": "error", "message": str(e)}, 500
