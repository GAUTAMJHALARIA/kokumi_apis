import frappe


@frappe.whitelist()
def employee_education_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Employee Education",
        fields=["name", "school_univ", "qualification", "level", "year_of_passing"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Employee Education")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_employee_educations(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Employee Education",
        fields=["name", "school_univ", "qualification", "level", "year_of_passing", "class_per", "maj_opt_subj"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Employee Education")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_employee_education(name):
    try:
        if frappe.db.exists("Employee Education", name):
            doc = frappe.get_doc("Employee Education", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Employee Education {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Employee Education Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_employee_education(**kwargs):
    try:
        doc = frappe.new_doc("Employee Education")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Employee Education created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Employee Education Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_employee_education(name, **kwargs):
    try:
        if frappe.db.exists("Employee Education", name):
            doc = frappe.get_doc("Employee Education", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Employee Education updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Employee Education {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Employee Education Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_employee_education(name):
    try:
        if frappe.db.exists("Employee Education", name):
            frappe.delete_doc("Employee Education", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Employee Education deleted successfully"}
        return {"status": "error", "message": f"Employee Education {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Employee Education Deletion Error")
        return {"status": "error", "message": str(e)}, 500
