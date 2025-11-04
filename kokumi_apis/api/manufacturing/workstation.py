import frappe


@frappe.whitelist()
def workstation_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Workstation",
        fields=["name", "workstation_name", "description", "status"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Workstation")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_workstations(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Workstation",
        fields=["name", "workstation_name", "description", "status"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Workstation")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_workstation(name):
    try:
        if frappe.db.exists("Workstation", name):
            doc = frappe.get_doc("Workstation", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Workstation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workstation Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_workstation(**kwargs):
    try:
        doc = frappe.new_doc("Workstation")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Workstation created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workstation Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_workstation(name, **kwargs):
    try:
        if frappe.db.exists("Workstation", name):
            doc = frappe.get_doc("Workstation", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Workstation updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Workstation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workstation Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_workstation(name):
    try:
        if frappe.db.exists("Workstation", name):
            frappe.delete_doc("Workstation", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Workstation deleted successfully"}
        return {"status": "error", "message": f"Workstation {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Workstation Deletion Error")
        return {"status": "error", "message": str(e)}, 500
