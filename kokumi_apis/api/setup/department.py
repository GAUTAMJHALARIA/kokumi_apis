import frappe


@frappe.whitelist()
def department_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Department",
        fields=["name", "department_name", "parent_department", "is_group"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Department")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_departments(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Department",
        fields=["name", "department_name", "parent_department", "is_group"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Department")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_department(name):
    try:
        if frappe.db.exists("Department", name):
            doc = frappe.get_doc("Department", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Department {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Department Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_department(**kwargs):
    try:
        doc = frappe.new_doc("Department")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Department created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Department Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_department(name, **kwargs):
    try:
        if frappe.db.exists("Department", name):
            doc = frappe.get_doc("Department", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Department updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Department {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Department Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_department(name):
    try:
        if frappe.db.exists("Department", name):
            frappe.delete_doc("Department", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Department deleted successfully"}
        return {"status": "error", "message": f"Department {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Department Deletion Error")
        return {"status": "error", "message": str(e)}, 500
