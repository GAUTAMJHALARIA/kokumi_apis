import frappe


@frappe.whitelist()
def tax_withheld_vouchers_dropdown(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Tax Withheld Vouchers",
        fields=["name", "voucher_type", "voucher_name", "taxable_amount"],
        start=start,
        page_length=page_length,
        order_by="creation desc",
    )
    total_count = frappe.db.count("Tax Withheld Vouchers")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_tax_withheld_voucherses(start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)
    items = frappe.get_all(
        "Tax Withheld Vouchers",
        fields=["name", "voucher_type", "voucher_name", "taxable_amount"],
        start=start,
        page_length=page_length,
        order_by="modified desc",
    )
    total_count = frappe.db.count("Tax Withheld Vouchers")
    return {
        "data": items,
        "total": total_count,
        "start": start,
        "page_length": page_length,
    }


@frappe.whitelist()
def get_tax_withheld_vouchers(name):
    try:
        if frappe.db.exists("Tax Withheld Vouchers", name):
            doc = frappe.get_doc("Tax Withheld Vouchers", name)
            return {"status": "success", "data": doc.as_dict()}
        return {"status": "error", "message": f"Tax Withheld Vouchers {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Withheld Vouchers Fetch Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_tax_withheld_vouchers(**kwargs):
    try:
        doc = frappe.new_doc("Tax Withheld Vouchers")
        doc.update(kwargs)
        doc.save(ignore_permissions=True)
        frappe.db.commit()
        return {"status": "success", "message": "Tax Withheld Vouchers created successfully", "data": doc.as_dict()}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Withheld Vouchers Creation Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_tax_withheld_vouchers(name, **kwargs):
    try:
        if frappe.db.exists("Tax Withheld Vouchers", name):
            doc = frappe.get_doc("Tax Withheld Vouchers", name)
            doc.update(kwargs)
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Tax Withheld Vouchers updated successfully", "data": doc.as_dict()}
        return {"status": "error", "message": f"Tax Withheld Vouchers {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Withheld Vouchers Update Error")
        return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_tax_withheld_vouchers(name):
    try:
        if frappe.db.exists("Tax Withheld Vouchers", name):
            frappe.delete_doc("Tax Withheld Vouchers", name, ignore_permissions=True)
            frappe.db.commit()
            return {"status": "success", "message": "Tax Withheld Vouchers deleted successfully"}
        return {"status": "error", "message": f"Tax Withheld Vouchers {name} not found"}, 404
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Tax Withheld Vouchers Deletion Error")
        return {"status": "error", "message": str(e)}, 500
