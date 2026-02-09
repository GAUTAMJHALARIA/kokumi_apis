import frappe


@frappe.whitelist()
def get_selling_settings():
    try:
        if frappe.db.exists("Selling Settings", "Selling Settings"):
            doc = frappe.get_doc("Selling Settings", "Selling Settings")
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": "Selling Settings not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Selling Settings Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_selling_settings(**kwargs):
    try:
        if frappe.db.exists("Selling Settings", "Selling Settings"):
            doc = frappe.get_doc("Selling Settings", "Selling Settings")
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Selling Settings updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": "Selling Settings not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Selling Settings Update Error")
        return {"status": "error", "message": str(e)}, 500
