import frappe


@frappe.whitelist()
def item_price_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item Price",
        fields=["name", "item_code", "price_list"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Item Price")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_item_prices(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item Price",
        fields=[
            "name",
            "item_code",
            "price_list",
            "currency",
            "uom",
            "price_list_rate",
            "valid_from",
            "valid_upto",
        ],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Item Price")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def create_item_price(**kwargs):
    try:
        doc = frappe.new_doc("Item Price")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {
            "status": "success",
            "message": "Item Price created successfully",
            "data": doc.as_dict(),
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Price Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def get_item_price(name):
    try:
        if frappe.db.exists("Item Price", name):
            doc = frappe.get_doc("Item Price", name)
            return {"status": "success", "data": doc.as_dict()}
        else:
            return {"status": "error", "message": f"Item Price {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Price Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_item_price(name, **kwargs):
    try:
        if frappe.db.exists("Item Price", name):
            doc = frappe.get_doc("Item Price", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Item Price updated successfully",
                "data": doc.as_dict(),
            }
        else:
            return {"status": "error", "message": f"Item Price {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Price Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_item_price(name):
    try:
        if frappe.db.exists("Item Price", name):
            frappe.delete_doc("Item Price", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Item Price deleted successfully"}
        else:
            return {"status": "error", "message": f"Item Price {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Price Deletion Error")
        return {"status": "error", "message": str(e)}, 500
