import frappe


@frappe.whitelist()
def sales_team_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Sales Team",
        fields=["name", "sales_person", "contact_no", "allocated_percentage", "allocated_amount"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Sales Team")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_sales_teams(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Sales Team",
        fields=["name", "sales_person", "contact_no", "allocated_percentage", "allocated_amount", "commission_rate", "incentives"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Sales Team")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_sales_team(name):
    try:
        if frappe.db.exists("Sales Team", name):
            doc = frappe.get_doc("Sales Team", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Sales Team {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Team Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_sales_team(**kwargs):
    try:
        doc = frappe.new_doc("Sales Team")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Sales Team created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Team Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_sales_team(name, **kwargs):
    try:
        if frappe.db.exists("Sales Team", name):
            doc = frappe.get_doc("Sales Team", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Sales Team updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Sales Team {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Team Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_sales_team(name):
    try:
        if frappe.db.exists("Sales Team", name):
            frappe.delete_doc("Sales Team", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Sales Team deleted successfully"}
        return {"status": "error", "message": f"Sales Team {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Sales Team Deletion Error")
        return {"status": "error", "message": str(e)}, 500
