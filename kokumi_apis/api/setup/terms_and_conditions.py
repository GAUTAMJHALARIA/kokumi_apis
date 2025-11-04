import frappe


@frappe.whitelist()
def terms_and_conditions_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Terms and Conditions",
        fields=["name", "title", "selling", "buying", "disabled"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Terms and Conditions")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_terms_and_conditions(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Terms and Conditions",
        fields=[
            "name",
            "title",
            "selling",
            "buying",
            "disabled",
            "modified",
        ],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Terms and Conditions")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_terms_and_conditions_detail(name):
    try:
        if frappe.db.exists("Terms and Conditions", name):
            doc = frappe.get_doc("Terms and Conditions", name)
            return {"status": "success", "data": doc.as_dict()}
        return {
            "status": "error",
            "message": f"Terms and Conditions {name} not found",
        }, 404
    except Exception as e:
        frappe.log_error(
            frappe.get_traceback(),
            "Terms and Conditions Fetch Error",
        )
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_terms_and_conditions(**kwargs):
    try:
        doc = frappe.new_doc("Terms and Conditions")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {
            "status": "success",
            "message": "Terms and Conditions created successfully",
            "data": doc.as_dict(),
        }
    except Exception as e:
        frappe.log_error(
            frappe.get_traceback(),
            "Terms and Conditions Creation Error",
        )
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_terms_and_conditions(name, **kwargs):
    try:
        if frappe.db.exists("Terms and Conditions", name):
            doc = frappe.get_doc("Terms and Conditions", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Terms and Conditions updated successfully",
                "data": doc.as_dict(),
            }
        return {
            "status": "error",
            "message": f"Terms and Conditions {name} not found",
        }, 404
    except Exception as e:
        frappe.log_error(
            frappe.get_traceback(),
            "Terms and Conditions Update Error",
        )
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_terms_and_conditions(name):
    try:
        if frappe.db.exists("Terms and Conditions", name):
            frappe.delete_doc("Terms and Conditions", name, ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Terms and Conditions deleted successfully",
            }
        return {
            "status": "error",
            "message": f"Terms and Conditions {name} not found",
        }, 404
    except Exception as e:
        frappe.log_error(
            frappe.get_traceback(),
            "Terms and Conditions Deletion Error",
        )
        return {"status": "error", "message": str(e)}, 500
