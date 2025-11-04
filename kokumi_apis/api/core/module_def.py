import frappe


@frappe.whitelist()
def module_def_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Module Def",
        fields=["name", "module_name", "app_name"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Module Def")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_module_defs(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Module Def",
        fields=["name", "module_name", "app_name"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Module Def")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_module_def(name):
    try:
        if frappe.db.exists("Module Def", name):
            doc = frappe.get_doc("Module Def", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Module Def {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Module Def Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_module_def(**kwargs):
    try:
        doc = frappe.new_doc("Module Def")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Module Def created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Module Def Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_module_def(name, **kwargs):
    try:
        if frappe.db.exists("Module Def", name):
            doc = frappe.get_doc("Module Def", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Module Def updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Module Def {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Module Def Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_module_def(name):
    try:
        if frappe.db.exists("Module Def", name):
            frappe.delete_doc("Module Def", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Module Def deleted successfully"}
        return {"status": "error", "message": f"Module Def {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Module Def Deletion Error")
        return {"status": "error", "message": str(e)}, 500
