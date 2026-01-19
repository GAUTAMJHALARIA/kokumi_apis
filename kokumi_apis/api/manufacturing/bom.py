import frappe

@frappe.whitelist()
def bom_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="creation desc"
    )
    total_count = frappe.db.count("BOM")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def bom_creator_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM Creator",
        fields=["name"],
        start=start,
        page_length=page_length,
        order_by="creation desc"
    )
    total_count = frappe.db.count("BOM Creator")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }


@frappe.whitelist()
def create_bom(**kwargs):
    try:
        doc = frappe.new_doc("BOM")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {
            "status": "success",
            "message": "BOM created successfully",
            "data": doc.as_dict()
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Creation Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500


@frappe.whitelist()
def get_boms(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "BOM",
        fields=["name", "item", "item_name", "is_active", "is_default"],
        start=start,
        page_length=page_length,
        order_by="name asc"
    )
    total_count = frappe.db.count("BOM")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def get_bom(name):
    try:
        if frappe.db.exists("BOM", name):
            doc = frappe.get_doc("BOM", name)
            return {
                "status": "success",
                "data": doc.as_dict()
            }
        else:
            return {
                "status": "error",
                "message": f"BOM {name} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Fetch Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500


@frappe.whitelist(allow_guest=True)
def get_bom_creators(start=0, page_length=20, filters=None):
    start = int(start)
    page_length = int(page_length)
    if filters:
        items = frappe.get_all(
            "BOM Creator",
            fields="*",
            filters=filters,
            start=start,
            page_length=page_length,
            order_by="name asc"
        )
        total_count = frappe.db.count("BOM Creator", filters=filters)
    else:
        items = frappe.get_all(
            "BOM Creator",
            fields="*",
            start=start,
            page_length=page_length,
            order_by="name asc"
        )
        total_count = frappe.db.count("BOM Creator")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length
    }

@frappe.whitelist()
def update_bom(name, **kwargs):
    try:
        if frappe.db.exists("BOM", name):
            doc = frappe.get_doc("BOM", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "BOM updated successfully",
                "data": doc.as_dict()
            }
        else:
            return {
                "status": "error",
                "message": f"BOM {name} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Update Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500

@frappe.whitelist()
def delete_bom(name):
    try:
        if frappe.db.exists("BOM", name):
            frappe.delete_doc("BOM", name, ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "BOM deleted successfully"
            }
        else:
            return {
                "status": "error",
                "message": f"BOM {name} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Deletion Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500

# CRUD APIs for BOM Creator
@frappe.whitelist()
def create_bom_creator(**kwargs):
    try:
        doc = frappe.new_doc("BOM Creator")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {
            "status": "success",
            "message": "BOM Creator created successfully",
            "data": doc.as_dict()
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Creator Creation Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500

@frappe.whitelist()
def get_bom_creator(name):
    try:
        if frappe.db.exists("BOM Creator", name):
            doc = frappe.get_doc("BOM Creator", name)
            return {
                "status": "success",
                "data": doc.as_dict()
            }
        else:
            return {
                "status": "error",
                "message": f"BOM Creator {name} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Creator Fetch Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500

@frappe.whitelist()
def update_bom_creator(name, **kwargs):
    try:
        if frappe.db.exists("BOM Creator", name):
            doc = frappe.get_doc("BOM Creator", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "BOM Creator updated successfully",
                "data": doc.as_dict()
            }
        else:
            return {
                "status": "error",
                "message": f"BOM Creator {name} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Creator Update Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500

@frappe.whitelist()
def delete_bom_creator(name):
    try:
        if frappe.db.exists("BOM Creator", name):
            frappe.delete_doc("BOM Creator", name, ignore_permissions=True)
            frappe.db.commit()
            return {
                "status": "success",
                "message": "BOM Creator deleted successfully"
            }
        else:
            return {
                "status": "error",
                "message": f"BOM Creator {name} not found"
            }, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "BOM Creator Deletion Error")
        return {
            "status": "error",
            "message": str(e)
        }, 500
