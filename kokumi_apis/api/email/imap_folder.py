import frappe


@frappe.whitelist()
def imap_folder_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "IMAP Folder",
        fields=["name", "folder_name", "append_to"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("IMAP Folder")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_imap_folders(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "IMAP Folder",
        fields=["name", "folder_name", "append_to"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("IMAP Folder")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_imap_folder(name):
    try:
        if frappe.db.exists("IMAP Folder", name):
            doc = frappe.get_doc("IMAP Folder", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"IMAP Folder {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "IMAP Folder Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_imap_folder(**kwargs):
    try:
        doc = frappe.new_doc("IMAP Folder")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "IMAP Folder created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "IMAP Folder Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_imap_folder(name, **kwargs):
    try:
        if frappe.db.exists("IMAP Folder", name):
            doc = frappe.get_doc("IMAP Folder", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "IMAP Folder updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"IMAP Folder {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "IMAP Folder Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_imap_folder(name):
    try:
        if frappe.db.exists("IMAP Folder", name):
            frappe.delete_doc("IMAP Folder", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "IMAP Folder deleted successfully"}
        return {"status": "error", "message": f"IMAP Folder {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "IMAP Folder Deletion Error")
        return {"status": "error", "message": str(e)}, 500
