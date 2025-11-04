import frappe


@frappe.whitelist()
def warehouse_type_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Warehouse Type",
        fields=["name", "description"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Warehouse Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_warehouse_types(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Warehouse Type",
        fields=["name", "description"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Warehouse Type")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_warehouse_type(name):
    try:
        if frappe.db.exists("Warehouse Type", name):
            doc = frappe.get_doc("Warehouse Type", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Warehouse Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Warehouse Type Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_warehouse_type(**kwargs):
    try:
        doc = frappe.new_doc("Warehouse Type")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {
            "status": "success",
            "message": "Warehouse Type created successfully",
            "data": doc.as_dict(),
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Warehouse Type Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_warehouse_type(name, **kwargs):
    try:
        if frappe.db.exists("Warehouse Type", name):
            doc = frappe.get_doc("Warehouse Type", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Warehouse Type updated successfully",
                "data": doc.as_dict(),
            }
        return {"status": "error", "message": f"Warehouse Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Warehouse Type Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_warehouse_type(name):
    try:
        if frappe.db.exists("Warehouse Type", name):
            frappe.delete_doc("Warehouse Type", name, ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Warehouse Type deleted successfully",
            }
        return {"status": "error", "message": f"Warehouse Type {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Warehouse Type Deletion Error")
        return {"status": "error", "message": str(e)}, 500
