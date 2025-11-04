import frappe


@frappe.whitelist()
def plant_floor_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Plant Floor",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Plant Floor")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_plant_floors(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Plant Floor",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Plant Floor")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_plant_floor(name):
    try:
        if frappe.db.exists("Plant Floor", name):
            doc = frappe.get_doc("Plant Floor", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Plant Floor {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Plant Floor Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_plant_floor(**kwargs):
    try:
        doc = frappe.new_doc("Plant Floor")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Plant Floor created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Plant Floor Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_plant_floor(name, **kwargs):
    try:
        if frappe.db.exists("Plant Floor", name):
            doc = frappe.get_doc("Plant Floor", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Plant Floor updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Plant Floor {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Plant Floor Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_plant_floor(name):
    try:
        if frappe.db.exists("Plant Floor", name):
            frappe.delete_doc("Plant Floor", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Plant Floor deleted successfully"}
        return {"status": "error", "message": f"Plant Floor {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Plant Floor Deletion Error")
        return {"status": "error", "message": str(e)}, 500
