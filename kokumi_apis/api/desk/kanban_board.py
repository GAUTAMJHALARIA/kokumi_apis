import frappe


@frappe.whitelist()
def kanban_board_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Kanban Board",
        fields=["name", "reference_doctype"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Kanban Board")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_kanban_boards(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Kanban Board",
        fields=["name", "reference_doctype"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Kanban Board")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_kanban_board(name):
    try:
        if frappe.db.exists("Kanban Board", name):
            doc = frappe.get_doc("Kanban Board", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Kanban Board {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Kanban Board Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_kanban_board(**kwargs):
    try:
        doc = frappe.new_doc("Kanban Board")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Kanban Board created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Kanban Board Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_kanban_board(name, **kwargs):
    try:
        if frappe.db.exists("Kanban Board", name):
            doc = frappe.get_doc("Kanban Board", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Kanban Board updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Kanban Board {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Kanban Board Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_kanban_board(name):
    try:
        if frappe.db.exists("Kanban Board", name):
            frappe.delete_doc("Kanban Board", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Kanban Board deleted successfully"}
        return {"status": "error", "message": f"Kanban Board {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Kanban Board Deletion Error")
        return {"status": "error", "message": str(e)}, 500
