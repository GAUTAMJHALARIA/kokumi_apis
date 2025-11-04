import frappe


@frappe.whitelist()
def production_plan_sub_assembly_item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Production Plan Sub Assembly Item",
        fields=["name", "qty", "bom_no", "production_item", "fg_warehouse"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Production Plan Sub Assembly Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_production_plan_sub_assembly_items(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Production Plan Sub Assembly Item",
        fields=["name", "qty", "bom_no", "production_item", "fg_warehouse", "type_of_manufacturing", "schedule_date"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Production Plan Sub Assembly Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_production_plan_sub_assembly_item(name):
    try:
        if frappe.db.exists("Production Plan Sub Assembly Item", name):
            doc = frappe.get_doc("Production Plan Sub Assembly Item", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Production Plan Sub Assembly Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Production Plan Sub Assembly Item Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_production_plan_sub_assembly_item(**kwargs):
    try:
        doc = frappe.new_doc("Production Plan Sub Assembly Item")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Production Plan Sub Assembly Item created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Production Plan Sub Assembly Item Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_production_plan_sub_assembly_item(name, **kwargs):
    try:
        if frappe.db.exists("Production Plan Sub Assembly Item", name):
            doc = frappe.get_doc("Production Plan Sub Assembly Item", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Production Plan Sub Assembly Item updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Production Plan Sub Assembly Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Production Plan Sub Assembly Item Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_production_plan_sub_assembly_item(name):
    try:
        if frappe.db.exists("Production Plan Sub Assembly Item", name):
            frappe.delete_doc("Production Plan Sub Assembly Item", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Production Plan Sub Assembly Item deleted successfully"}
        return {"status": "error", "message": f"Production Plan Sub Assembly Item {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Production Plan Sub Assembly Item Deletion Error")
        return {"status": "error", "message": str(e)}, 500
