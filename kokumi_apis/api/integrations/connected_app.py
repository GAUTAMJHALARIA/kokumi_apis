import frappe


@frappe.whitelist()
def connected_app_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Connected App",
        fields=["name", "provider_name", "client_id"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Connected App")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_connected_apps(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Connected App",
        fields=["name", "provider_name", "client_id"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Connected App")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_connected_app(name):
    try:
        if frappe.db.exists("Connected App", name):
            doc = frappe.get_doc("Connected App", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Connected App {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Connected App Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_connected_app(**kwargs):
    try:
        doc = frappe.new_doc("Connected App")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Connected App created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Connected App Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_connected_app(name, **kwargs):
    try:
        if frappe.db.exists("Connected App", name):
            doc = frappe.get_doc("Connected App", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Connected App updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Connected App {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Connected App Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_connected_app(name):
    try:
        if frappe.db.exists("Connected App", name):
            frappe.delete_doc("Connected App", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Connected App deleted successfully"}
        return {"status": "error", "message": f"Connected App {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Connected App Deletion Error")
        return {"status": "error", "message": str(e)}, 500
