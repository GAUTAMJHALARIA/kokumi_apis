import frappe


@frappe.whitelist()
def get_manufacturing_settings():
    try:
        if frappe.db.exists("Manufacturing Settings", "Manufacturing Settings"):
            doc = frappe.get_doc("Manufacturing Settings", "Manufacturing Settings")
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": "Manufacturing Settings not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Manufacturing Settings Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_manufacturing_settings(**kwargs):
    try:
        if frappe.db.exists("Manufacturing Settings", "Manufacturing Settings"):
            doc = frappe.get_doc("Manufacturing Settings", "Manufacturing Settings")
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Manufacturing Settings updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": "Manufacturing Settings not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Manufacturing Settings Update Error")
        return {"status": "error", "message": str(e)}, 500
