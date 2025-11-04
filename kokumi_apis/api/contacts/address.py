import frappe


@frappe.whitelist()
def address_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Address",
        fields=["name", "address_type", "city"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Address")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_addresses(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Address",
        fields=["name", "address_type", "city"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Address")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_address(name):
    try:
        if frappe.db.exists("Address", name):
            doc = frappe.get_doc("Address", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Address {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Address Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_address(**kwargs):
    try:
        doc = frappe.new_doc("Address")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Address created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Address Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_address(name, **kwargs):
    try:
        if frappe.db.exists("Address", name):
            doc = frappe.get_doc("Address", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Address updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Address {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Address Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_address(name):
    try:
        if frappe.db.exists("Address", name):
            frappe.delete_doc("Address", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Address deleted successfully"}
        return {"status": "error", "message": f"Address {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Address Deletion Error")
        return {"status": "error", "message": str(e)}, 500
