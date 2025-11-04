import frappe


@frappe.whitelist()
def loyalty_program_collection_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Loyalty Program Collection",
        fields=["name", "tier_name", "collection_factor"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Loyalty Program Collection")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_loyalty_program_collections(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Loyalty Program Collection",
        fields=["name", "tier_name", "collection_factor"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Loyalty Program Collection")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_loyalty_program_collection(name):
    try:
        if frappe.db.exists("Loyalty Program Collection", name):
            doc = frappe.get_doc("Loyalty Program Collection", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Loyalty Program Collection {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Loyalty Program Collection Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_loyalty_program_collection(**kwargs):
    try:
        doc = frappe.new_doc("Loyalty Program Collection")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Loyalty Program Collection created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Loyalty Program Collection Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_loyalty_program_collection(name, **kwargs):
    try:
        if frappe.db.exists("Loyalty Program Collection", name):
            doc = frappe.get_doc("Loyalty Program Collection", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Loyalty Program Collection updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Loyalty Program Collection {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Loyalty Program Collection Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_loyalty_program_collection(name):
    try:
        if frappe.db.exists("Loyalty Program Collection", name):
            frappe.delete_doc("Loyalty Program Collection", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Loyalty Program Collection deleted successfully"}
        return {"status": "error", "message": f"Loyalty Program Collection {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Loyalty Program Collection Deletion Error")
        return {"status": "error", "message": str(e)}, 500
