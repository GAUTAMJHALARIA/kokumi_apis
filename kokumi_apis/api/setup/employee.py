import frappe


@frappe.whitelist()
def employee_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Employee",
        fields=["name", "employee_name", "designation"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Employee")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_employees(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Employee",
        fields=["name", "employee_name", "designation"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Employee")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_employee(name):
    try:
        if frappe.db.exists("Employee", name):
            doc = frappe.get_doc("Employee", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Employee {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Employee Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_employee(**kwargs):
    try:
        doc = frappe.new_doc("Employee")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Employee created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Employee Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_employee(name, **kwargs):
    try:
        if frappe.db.exists("Employee", name):
            doc = frappe.get_doc("Employee", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Employee updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Employee {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Employee Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_employee(name):
    try:
        if frappe.db.exists("Employee", name):
            frappe.delete_doc("Employee", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Employee deleted successfully"}
        return {"status": "error", "message": f"Employee {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Employee Deletion Error")
        return {"status": "error", "message": str(e)}, 500
