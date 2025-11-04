import frappe


@frappe.whitelist()
def pos_item_group_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "POS Item Group",
        fields=["name", "item_group"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("POS Item Group")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pos_item_groups(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "POS Item Group",
        fields=["name", "item_group"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("POS Item Group")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_pos_item_group(name):
    try:
        if frappe.db.exists("POS Item Group", name):
            doc = frappe.get_doc("POS Item Group", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"POS Item Group {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Item Group Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_pos_item_group(**kwargs):
    try:
        doc = frappe.new_doc("POS Item Group")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "POS Item Group created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Item Group Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_pos_item_group(name, **kwargs):
    try:
        if frappe.db.exists("POS Item Group", name):
            doc = frappe.get_doc("POS Item Group", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "POS Item Group updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"POS Item Group {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Item Group Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_pos_item_group(name):
    try:
        if frappe.db.exists("POS Item Group", name):
            frappe.delete_doc("POS Item Group", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "POS Item Group deleted successfully"}
        return {"status": "error", "message": f"POS Item Group {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "POS Item Group Deletion Error")
        return {"status": "error", "message": str(e)}, 500
