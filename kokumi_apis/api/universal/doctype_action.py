import frappe

@frappe.whitelist()
def submit_document(doctype, name):
    try:
        if not frappe.db.exists(doctype, name):
            return {"status": "error", "message": f"{doctype} {name} not found"}, 404

        doc = frappe.get_doc(doctype, name)
        doc.submit()
        frappe.db.commit()

        return {
            "status": "success", 
            "message": f"{doctype} submitted successfully", 
        }

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), f"{doctype} Submit Error")
        return {"status": "error", "message": str(e)}, 500

@frappe.whitelist()
def cancel_document(doctype, name):
    try:
        if not frappe.db.exists(doctype, name):
            return {"status": "error", "message": f"{doctype} {name} not found"}, 404

        doc = frappe.get_doc(doctype, name)
        doc.cancel()
        frappe.db.commit()

        return {
            "status": "success", 
            "message": f"{doctype} cancelled successfully", 
        }

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), f"{doctype} Cancel Error")
        return {"status": "error", "message": str(e)}, 500
