import frappe


@frappe.whitelist()
def employee_external_work_history_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Employee External Work History",
        fields=["name", "company_name", "designation", "salary", "address"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Employee External Work History")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_employee_external_work_histories(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Employee External Work History",
        fields=["name", "company_name", "designation", "salary", "address", "contact", "total_experience"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Employee External Work History")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_employee_external_work_history(name):
    try:
        if frappe.db.exists("Employee External Work History", name):
            doc = frappe.get_doc("Employee External Work History", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Employee External Work History {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Employee External Work History Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_employee_external_work_history(**kwargs):
    try:
        doc = frappe.new_doc("Employee External Work History")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Employee External Work History created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Employee External Work History Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_employee_external_work_history(name, **kwargs):
    try:
        if frappe.db.exists("Employee External Work History", name):
            doc = frappe.get_doc("Employee External Work History", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Employee External Work History updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Employee External Work History {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Employee External Work History Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_employee_external_work_history(name):
    try:
        if frappe.db.exists("Employee External Work History", name):
            frappe.delete_doc("Employee External Work History", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Employee External Work History deleted successfully"}
        return {"status": "error", "message": f"Employee External Work History {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Employee External Work History Deletion Error")
        return {"status": "error", "message": str(e)}, 500
