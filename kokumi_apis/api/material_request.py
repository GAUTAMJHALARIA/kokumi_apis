import frappe

@frappe.whitelist()
def material_request_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Material Request",
        fields=["name as id", "name"],
        start=start,
        page_length=page_length,
        order_by="creation desc"
    )
    total_count = frappe.db.count("Material Request")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }
@frappe.whitelist()
def get_material_requests(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Material Request",
        fields=["name", "material_request_type", "status", "transaction_date", "company"],
        start=start,
        page_length=page_length,
        order_by="transaction_date desc"
    )
    total_count = frappe.db.count("Material Request")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }


@frappe.whitelist()
def create_material_request(**kwargs):
    try:
        doc = frappe.new_doc("Material Request")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {
            "status": "success",
            "message": "Material Request created successfully",
            "data": doc.as_dict()
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Material Request Creation Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500

@frappe.whitelist()
def get_material_request(name):
    try:
        if frappe.db.exists("Material Request", name):
            doc = frappe.get_doc("Material Request", name)
            return {
                "status": "success",
                "data": doc.as_dict()
            }
        else:
            return {
                "status": "error",
                "message": f"Material Request {name} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Material Request Fetch Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500

@frappe.whitelist()
def update_material_request(name, **kwargs):
    try:
        if frappe.db.exists("Material Request", name):
            doc = frappe.get_doc("Material Request", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Material Request updated successfully",
                "data": doc.as_dict()
            }
        else:
            return {
                "status": "error",
                "message": f"Material Request {name} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Material Request Update Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500

@frappe.whitelist()
def delete_material_request(name):
    try:
        if frappe.db.exists("Material Request", name):
            frappe.delete_doc("Material Request", name, ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Material Request deleted successfully"
            }
        else:
            return {
                "status": "error",
                "message": f"Material Request {name} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Material Request Deletion Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500
