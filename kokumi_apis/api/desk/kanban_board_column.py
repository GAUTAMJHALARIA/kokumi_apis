import frappe


@frappe.whitelist()
def kanban_board_column_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Kanban Board Column",
        fields=["name", "column_name", "status", "indicator"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Kanban Board Column")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_kanban_board_columns(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Kanban Board Column",
        fields=["name", "column_name", "status", "indicator"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Kanban Board Column")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_kanban_board_column(name):
    try:
        if frappe.db.exists("Kanban Board Column", name):
            doc = frappe.get_doc("Kanban Board Column", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Kanban Board Column {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Kanban Board Column Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_kanban_board_column(**kwargs):
    try:
        doc = frappe.new_doc("Kanban Board Column")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Kanban Board Column created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Kanban Board Column Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_kanban_board_column(name, **kwargs):
    try:
        if frappe.db.exists("Kanban Board Column", name):
            doc = frappe.get_doc("Kanban Board Column", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Kanban Board Column updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Kanban Board Column {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Kanban Board Column Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_kanban_board_column(name):
    try:
        if frappe.db.exists("Kanban Board Column", name):
            frappe.delete_doc("Kanban Board Column", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Kanban Board Column deleted successfully"}
        return {"status": "error", "message": f"Kanban Board Column {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Kanban Board Column Deletion Error")
        return {"status": "error", "message": str(e)}, 500
