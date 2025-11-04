import frappe


@frappe.whitelist()
def promotional_scheme_product_discount_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Promotional Scheme Product Discount",
        fields=["name", "min_qty", "max_qty", "min_amount", "max_amount"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Promotional Scheme Product Discount")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_promotional_scheme_product_discounts(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Promotional Scheme Product Discount",
        fields=["name", "min_qty", "max_qty", "min_amount", "max_amount", "free_item", "free_qty"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Promotional Scheme Product Discount")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_promotional_scheme_product_discount(name):
    try:
        if frappe.db.exists("Promotional Scheme Product Discount", name):
            doc = frappe.get_doc("Promotional Scheme Product Discount", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Promotional Scheme Product Discount {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Promotional Scheme Product Discount Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_promotional_scheme_product_discount(**kwargs):
    try:
        doc = frappe.new_doc("Promotional Scheme Product Discount")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Promotional Scheme Product Discount created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Promotional Scheme Product Discount Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_promotional_scheme_product_discount(name, **kwargs):
    try:
        if frappe.db.exists("Promotional Scheme Product Discount", name):
            doc = frappe.get_doc("Promotional Scheme Product Discount", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Promotional Scheme Product Discount updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Promotional Scheme Product Discount {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Promotional Scheme Product Discount Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_promotional_scheme_product_discount(name):
    try:
        if frappe.db.exists("Promotional Scheme Product Discount", name):
            frappe.delete_doc("Promotional Scheme Product Discount", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Promotional Scheme Product Discount deleted successfully"}
        return {"status": "error", "message": f"Promotional Scheme Product Discount {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Promotional Scheme Product Discount Deletion Error")
        return {"status": "error", "message": str(e)}, 500
