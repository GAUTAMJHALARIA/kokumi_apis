import frappe


@frappe.whitelist()
def coupon_code_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Coupon Code",
        fields=["name", "coupon_type", "valid_from"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Coupon Code")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_coupon_codes(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Coupon Code",
        fields=["name", "coupon_type", "valid_from"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Coupon Code")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_coupon_code(name):
    try:
        if frappe.db.exists("Coupon Code", name):
            doc = frappe.get_doc("Coupon Code", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Coupon Code {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Coupon Code Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_coupon_code(**kwargs):
    try:
        doc = frappe.new_doc("Coupon Code")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Coupon Code created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Coupon Code Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_coupon_code(name, **kwargs):
    try:
        if frappe.db.exists("Coupon Code", name):
            doc = frappe.get_doc("Coupon Code", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Coupon Code updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Coupon Code {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Coupon Code Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_coupon_code(name):
    try:
        if frappe.db.exists("Coupon Code", name):
            frappe.delete_doc("Coupon Code", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Coupon Code deleted successfully"}
        return {"status": "error", "message": f"Coupon Code {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Coupon Code Deletion Error")
        return {"status": "error", "message": str(e)}, 500
