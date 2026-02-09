import frappe


@frappe.whitelist()
def production_plan_material_request_warehouse_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Production Plan Material Request Warehouse",
        fields=["name", "warehouse", "material_request"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Production Plan Material Request Warehouse")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_production_plan_material_request_warehouses(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Production Plan Material Request Warehouse",
        fields=["name", "warehouse", "material_request", "parent"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Production Plan Material Request Warehouse")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_production_plan_material_request_warehouse(name):
    try:
        if frappe.db.exists("Production Plan Material Request Warehouse", name):
            doc = frappe.get_doc("Production Plan Material Request Warehouse", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Production Plan Material Request Warehouse {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Production Plan Material Request Warehouse Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_production_plan_material_request_warehouse(**kwargs):
    try:
        doc = frappe.new_doc("Production Plan Material Request Warehouse")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Production Plan Material Request Warehouse created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Production Plan Material Request Warehouse Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_production_plan_material_request_warehouse(name, **kwargs):
    try:
        if frappe.db.exists("Production Plan Material Request Warehouse", name):
            doc = frappe.get_doc("Production Plan Material Request Warehouse", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Production Plan Material Request Warehouse updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Production Plan Material Request Warehouse {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Production Plan Material Request Warehouse Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_production_plan_material_request_warehouse(name):
    try:
        if frappe.db.exists("Production Plan Material Request Warehouse", name):
            frappe.delete_doc("Production Plan Material Request Warehouse", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Production Plan Material Request Warehouse deleted successfully"}
        return {"status": "error", "message": f"Production Plan Material Request Warehouse {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Production Plan Material Request Warehouse Deletion Error")
        return {"status": "error", "message": str(e)}, 500
