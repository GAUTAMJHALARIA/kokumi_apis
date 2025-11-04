import frappe


@frappe.whitelist()
def manufacturer_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Manufacturer",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Manufacturer")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_manufacturers(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Manufacturer",
        fields=["name", "website", "country"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Manufacturer")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def create_manufacturer(**kwargs):
    try:
        doc = frappe.new_doc("Manufacturer")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {
            "status": "success",
            "message": "Manufacturer created successfully",
            "data": doc.as_dict(),
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Manufacturer Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def get_manufacturer(name):
    try:
        if frappe.db.exists("Manufacturer", name):
            doc = frappe.get_doc("Manufacturer", name)
            return {"status": "success", "data": doc.as_dict()}
        else:
            return {"status": "error", "message": f"Manufacturer {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Manufacturer Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_manufacturer(name, **kwargs):
    try:
        if frappe.db.exists("Manufacturer", name):
            doc = frappe.get_doc("Manufacturer", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Manufacturer updated successfully",
                "data": doc.as_dict(),
            }
        else:
            return {"status": "error", "message": f"Manufacturer {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Manufacturer Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_manufacturer(name):
    try:
        if frappe.db.exists("Manufacturer", name):
            frappe.delete_doc("Manufacturer", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Manufacturer deleted successfully"}
        else:
            return {"status": "error", "message": f"Manufacturer {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Manufacturer Deletion Error")
        return {"status": "error", "message": str(e)}, 500
