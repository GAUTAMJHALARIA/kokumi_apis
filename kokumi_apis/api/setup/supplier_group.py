import frappe


@frappe.whitelist()
def supplier_group_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier Group",
        fields=["name", "parent_supplier_group", "is_group"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Supplier Group")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_supplier_groups(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier Group",
        fields=["name", "parent_supplier_group", "is_group"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Supplier Group")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_supplier_group(name):
    try:
        if frappe.db.exists("Supplier Group", name):
            doc = frappe.get_doc("Supplier Group", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Supplier Group {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Group Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_supplier_group(**kwargs):
    try:
        doc = frappe.new_doc("Supplier Group")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Supplier Group created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Group Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_supplier_group(name, **kwargs):
    try:
        if frappe.db.exists("Supplier Group", name):
            doc = frappe.get_doc("Supplier Group", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Supplier Group updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Supplier Group {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Group Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_supplier_group(name):
    try:
        if frappe.db.exists("Supplier Group", name):
            frappe.delete_doc("Supplier Group", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Supplier Group deleted successfully"}
        return {"status": "error", "message": f"Supplier Group {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Group Deletion Error")
        return {"status": "error", "message": str(e)}, 500
