import frappe


@frappe.whitelist()
def price_list_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Price List",
        fields=["name", "price_list_name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Price List")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_price_lists(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Price List",
        fields=[
            "name",
            "price_list_name",
            "currency",
            "enabled",
            "buying",
            "selling",
        ],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Price List")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def create_price_list(**kwargs):
    try:
        doc = frappe.new_doc("Price List")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {
            "status": "success",
            "message": "Price List created successfully",
            "data": doc.as_dict(),
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Price List Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def get_price_list(name):
    try:
        if frappe.db.exists("Price List", name):
            doc = frappe.get_doc("Price List", name)
            return {"status": "success", "data": doc.as_dict()}
        else:
            return {"status": "error", "message": f"Price List {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Price List Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_price_list(name, **kwargs):
    try:
        if frappe.db.exists("Price List", name):
            doc = frappe.get_doc("Price List", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Price List updated successfully",
                "data": doc.as_dict(),
            }
        else:
            return {"status": "error", "message": f"Price List {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Price List Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_price_list(name):
    try:
        if frappe.db.exists("Price List", name):
            frappe.delete_doc("Price List", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Price List deleted successfully"}
        else:
            return {"status": "error", "message": f"Price List {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Price List Deletion Error")
        return {"status": "error", "message": str(e)}, 500
