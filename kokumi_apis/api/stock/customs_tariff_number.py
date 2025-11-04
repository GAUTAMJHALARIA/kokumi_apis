import frappe


@frappe.whitelist()
def customs_tariff_number_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Customs Tariff Number",
        fields=["name", "tariff_number", "description"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Customs Tariff Number")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_customs_tariff_numbers(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Customs Tariff Number",
        fields=["name", "tariff_number", "description"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Customs Tariff Number")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_customs_tariff_number(name):
    try:
        if frappe.db.exists("Customs Tariff Number", name):
            doc = frappe.get_doc("Customs Tariff Number", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Customs Tariff Number {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Customs Tariff Number Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_customs_tariff_number(**kwargs):
    try:
        doc = frappe.new_doc("Customs Tariff Number")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Customs Tariff Number created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Customs Tariff Number Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_customs_tariff_number(name, **kwargs):
    try:
        if frappe.db.exists("Customs Tariff Number", name):
            doc = frappe.get_doc("Customs Tariff Number", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Customs Tariff Number updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Customs Tariff Number {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Customs Tariff Number Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_customs_tariff_number(name):
    try:
        if frappe.db.exists("Customs Tariff Number", name):
            frappe.delete_doc("Customs Tariff Number", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Customs Tariff Number deleted successfully"}
        return {"status": "error", "message": f"Customs Tariff Number {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Customs Tariff Number Deletion Error")
        return {"status": "error", "message": str(e)}, 500
