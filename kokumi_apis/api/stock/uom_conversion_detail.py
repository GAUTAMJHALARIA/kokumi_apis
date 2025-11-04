import frappe


@frappe.whitelist()
def uom_conversion_detail_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "UOM Conversion Detail",
        fields=["name", "uom", "conversion_factor"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("UOM Conversion Detail")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_uom_conversion_details(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "UOM Conversion Detail",
        fields=["name", "uom", "conversion_factor"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("UOM Conversion Detail")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_uom_conversion_detail(name):
    try:
        if frappe.db.exists("UOM Conversion Detail", name):
            doc = frappe.get_doc("UOM Conversion Detail", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"UOM Conversion Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "UOM Conversion Detail Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_uom_conversion_detail(**kwargs):
    try:
        doc = frappe.new_doc("UOM Conversion Detail")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "UOM Conversion Detail created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "UOM Conversion Detail Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_uom_conversion_detail(name, **kwargs):
    try:
        if frappe.db.exists("UOM Conversion Detail", name):
            doc = frappe.get_doc("UOM Conversion Detail", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "UOM Conversion Detail updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"UOM Conversion Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "UOM Conversion Detail Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_uom_conversion_detail(name):
    try:
        if frappe.db.exists("UOM Conversion Detail", name):
            frappe.delete_doc("UOM Conversion Detail", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "UOM Conversion Detail deleted successfully"}
        return {"status": "error", "message": f"UOM Conversion Detail {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "UOM Conversion Detail Deletion Error")
        return {"status": "error", "message": str(e)}, 500
