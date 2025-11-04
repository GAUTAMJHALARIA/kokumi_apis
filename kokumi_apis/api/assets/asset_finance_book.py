import frappe


@frappe.whitelist()
def asset_finance_book_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Asset Finance Book",
        fields=["name", "finance_book", "depreciation_method", "total_number_of_depreciations", "frequency_of_depreciation"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Asset Finance Book")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_asset_finance_books(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Asset Finance Book",
        fields=["name", "finance_book", "depreciation_method", "total_number_of_depreciations", "frequency_of_depreciation", "depreciation_start_date"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Asset Finance Book")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_asset_finance_book(name):
    try:
        if frappe.db.exists("Asset Finance Book", name):
            doc = frappe.get_doc("Asset Finance Book", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Asset Finance Book {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Asset Finance Book Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_asset_finance_book(**kwargs):
    try:
        doc = frappe.new_doc("Asset Finance Book")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Asset Finance Book created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Asset Finance Book Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_asset_finance_book(name, **kwargs):
    try:
        if frappe.db.exists("Asset Finance Book", name):
            doc = frappe.get_doc("Asset Finance Book", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Asset Finance Book updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Asset Finance Book {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Asset Finance Book Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_asset_finance_book(name):
    try:
        if frappe.db.exists("Asset Finance Book", name):
            frappe.delete_doc("Asset Finance Book", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Asset Finance Book deleted successfully"}
        return {"status": "error", "message": f"Asset Finance Book {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Asset Finance Book Deletion Error")
        return {"status": "error", "message": str(e)}, 500
