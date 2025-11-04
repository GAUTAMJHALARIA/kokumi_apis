import frappe


@frappe.whitelist()
def putaway_rule_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Putaway Rule",
        fields=["name", "warehouse", "capacity", "priority"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Putaway Rule")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_putaway_rules(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Putaway Rule",
        fields=["name", "warehouse", "capacity", "priority"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Putaway Rule")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_putaway_rule(name):
    try:
        if frappe.db.exists("Putaway Rule", name):
            doc = frappe.get_doc("Putaway Rule", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Putaway Rule {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Putaway Rule Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_putaway_rule(**kwargs):
    try:
        doc = frappe.new_doc("Putaway Rule")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Putaway Rule created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Putaway Rule Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_putaway_rule(name, **kwargs):
    try:
        if frappe.db.exists("Putaway Rule", name):
            doc = frappe.get_doc("Putaway Rule", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Putaway Rule updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Putaway Rule {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Putaway Rule Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_putaway_rule(name):
    try:
        if frappe.db.exists("Putaway Rule", name):
            frappe.delete_doc("Putaway Rule", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Putaway Rule deleted successfully"}
        return {"status": "error", "message": f"Putaway Rule {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Putaway Rule Deletion Error")
        return {"status": "error", "message": str(e)}, 500
