import frappe

@frappe.whitelist()
def supplier_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier",
        fields=["name as id", "supplier_name as name"],
        start=start,
        page_length=page_length,
        order_by="creation desc"
    )
    total_count = frappe.db.count("Supplier")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def create_supplier(**kwargs):
    try:
        doc = frappe.new_doc("Supplier")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {
            "status": "success",
            "message": "Supplier created successfully",
            "data": doc.as_dict()
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Creation Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500


@frappe.whitelist()
def get_suppliers(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Supplier",
        fields=["name", "supplier_name", "supplier_group", "country", "disabled"],
        start=start,
        page_length=page_length,
        order_by="supplier_name asc"
    )
    total_count = frappe.db.count("Supplier")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def update_supplier(name, **kwargs):
    try:
        if frappe.db.exists("Supplier", name):
            doc = frappe.get_doc("Supplier", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Supplier updated successfully",
                "data": doc.as_dict()
            }
        else:
            return {
                "status": "error",
                "message": f"Supplier {name} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Update Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500

@frappe.whitelist()
def delete_supplier(name):
    try:
        if frappe.db.exists("Supplier", name):
            frappe.delete_doc("Supplier", name, ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Supplier deleted successfully"
            }
        else:
            return {
                "status": "error",
                "message": f"Supplier {name} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Supplier Deletion Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500
