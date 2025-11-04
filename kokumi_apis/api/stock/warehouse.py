import frappe


@frappe.whitelist()
def warehouse_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Warehouse",
        fields=["name", "warehouse_name", "company"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Warehouse")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_warehouses(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Warehouse",
        fields=[
            "name",
            "warehouse_name",
            "company",
            "parent_warehouse",
            "warehouse_type",
            "is_group",
            "disabled",
        ],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Warehouse")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_warehouse(name):
    try:
        if frappe.db.exists("Warehouse", name):
            doc = frappe.get_doc("Warehouse", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Warehouse {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Warehouse Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_warehouse(**kwargs):
    try:
        doc = frappe.new_doc("Warehouse")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {
            "status": "success",
            "message": "Warehouse created successfully",
            "data": doc.as_dict(),
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Warehouse Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_warehouse(name, **kwargs):
    try:
        if frappe.db.exists("Warehouse", name):
            doc = frappe.get_doc("Warehouse", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Warehouse updated successfully",
                "data": doc.as_dict(),
            }
        return {"status": "error", "message": f"Warehouse {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Warehouse Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_warehouse(name):
    try:
        if frappe.db.exists("Warehouse", name):
            frappe.delete_doc("Warehouse", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Warehouse deleted successfully"}
        return {"status": "error", "message": f"Warehouse {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Warehouse Deletion Error")
        return {"status": "error", "message": str(e)}, 500
