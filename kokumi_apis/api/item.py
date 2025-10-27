import frappe
from frappe import _

@frappe.whitelist()
def item_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Item",
        fields=["name as id", "item_name as name"],
        start=start,
        page_length=page_length,
        order_by="creation desc"
    )
    total_count = frappe.db.count("Item")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }


@frappe.whitelist()
def create_item(**kwargs):
    """
    Create a new item
    Required params: item_code, item_name, item_group, stock_uom
    """
    try:
        if not frappe.db.exists("Item", {"item_code": kwargs.get('item_code')}):
            doc = frappe.new_doc("Item")
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Item created successfully",
                "data": doc.as_dict()
            }
        else:
            return {
                "status": "error",
                "message": f"Item with code {kwargs.get('item_code')} already exists"
            }, 400
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Creation Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500

@frappe.whitelist()
def get_item(item_code):
    """
    Get item by item_code
    """
    try:
        if frappe.db.exists("Item", item_code):
            item = frappe.get_doc("Item", item_code)
            return {
                "status": "success",
                "data": item.as_dict()
            }
        else:
            return {
                "status": "error",
                "message": f"Item {item_code} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Fetch Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500

@frappe.whitelist()
def get_items(page=1, page_size=20):
    """
    Get all items with pagination
    """
    try:
        start = (int(page) - 1) * int(page_size)
        items = frappe.get_list(
            "Item",
            fields=["name", "item_code", "item_name", "item_group", "stock_uom", "disabled"],
            start=start,
            page_length=page_size,
            order_by="modified desc"
        )
        
        total_items = frappe.db.count("Item")
        total_pages = (total_items + int(page_size) - 1) // int(page_size)
        
        return {
            "status": "success",
            "data": items,
            "pagination": {
                "total_items": total_items,
                "page": int(page),
                "page_size": int(page_size),
                "total_pages": total_pages,
                "has_next": int(page) < total_pages,
                "has_prev": int(page) > 1
            }
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Items Fetch Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500

@frappe.whitelist()
def update_item(item_code, **kwargs):
    """
    Update an existing item
    """
    try:
        if frappe.db.exists("Item", item_code):
            doc = frappe.get_doc("Item", item_code)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Item updated successfully",
                "data": doc.as_dict()
            }
        else:
            return {
                "status": "error",
                "message": f"Item {item_code} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Update Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500

@frappe.whitelist()
def delete_item(item_code):
    """
    Delete an item
    """
    try:
        if frappe.db.exists("Item", item_code):
            frappe.delete_doc("Item", item_code, ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "Item deleted successfully"
            }
        else:
            return {
                "status": "error",
                "message": f"Item {item_code} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Item Deletion Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500