import frappe


@frappe.whitelist()
def pos_customer_group_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "POS Customer Group",
        fields=["name", "customer_group"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("POS Customer Group")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pos_customer_groups(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "POS Customer Group",
        fields=["name", "customer_group"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("POS Customer Group")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pos_customer_group(name):
    try:
        if frappe.db.exists("POS Customer Group", name):
            doc = frappe.get_doc("POS Customer Group", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"POS Customer Group {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Customer Group Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_pos_customer_group(**kwargs):
    try:
        doc = frappe.new_doc("POS Customer Group")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "POS Customer Group created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Customer Group Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_pos_customer_group(name, **kwargs):
    try:
        if frappe.db.exists("POS Customer Group", name):
            doc = frappe.get_doc("POS Customer Group", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "POS Customer Group updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"POS Customer Group {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Customer Group Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_pos_customer_group(name):
    try:
        if frappe.db.exists("POS Customer Group", name):
            frappe.delete_doc("POS Customer Group", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "POS Customer Group deleted successfully"}
        return {"status": "error", "message": f"POS Customer Group {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Customer Group Deletion Error")
        return {"status": "error", "message": str(e)}, 500
