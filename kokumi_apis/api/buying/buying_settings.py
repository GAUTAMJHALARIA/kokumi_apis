import frappe


@frappe.whitelist()
def get_buying_settings():
    try:
        if frappe.db.exists("Buying Settings", "Buying Settings"):
            doc = frappe.get_doc("Buying Settings", "Buying Settings")
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": "Buying Settings not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Buying Settings Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_buying_settings(**kwargs):
    try:
        if frappe.db.exists("Buying Settings", "Buying Settings"):
            doc = frappe.get_doc("Buying Settings", "Buying Settings")
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Buying Settings updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": "Buying Settings not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Buying Settings Update Error")
        return {"status": "error", "message": str(e)}, 500
