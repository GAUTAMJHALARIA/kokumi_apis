import frappe


@frappe.whitelist()
def payment_entry_dropdown(start=0, page_length=20):
	start = int(start)
	page_length = int(page_length)
	items = frappe.get_all(
		"Payment Entry",
		fields=["name", "payment_type", "party_type", "party", "paid_amount", "company"],
		start=start,
		page_length=page_length,
		order_by="creation desc",
	)
	total_count = frappe.db.count("Payment Entry")
	return {
		"data": items,
		"total": total_count,
		"start": start,
		"page_length": page_length,
	}


@frappe.whitelist()
def get_payment_entries(start=0, page_length=20):
	start = int(start)
	page_length = int(page_length)
	items = frappe.get_all(
		"Payment Entry",
		fields=[
			"name",
			"payment_type",
			"party_type",
			"party",
			"party_name",
			"paid_from",
			"paid_to",
			"paid_amount",
			"received_amount",
			"company",
			"posting_date",
			"mode_of_payment",
			"reference_no",
			"reference_date",
			"docstatus",
		],
		start=start,
		page_length=page_length,
		order_by="modified desc",
	)
	total_count = frappe.db.count("Payment Entry")
	return {
		"data": items,
		"total": total_count,
		"start": start,
		"page_length": page_length,
	}


@frappe.whitelist()
def get_payment_entry(name):
	try:
		if frappe.db.exists("Payment Entry", name):
			doc = frappe.get_doc("Payment Entry", name)
			return {"status": "success", "data": doc.as_dict()}
		return {"status": "error", "message": f"Payment Entry {name} not found"}, 404
	except Exception as e:
		frappe.log_error(frappe.get_traceback(), "Payment Entry Fetch Error")
		return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def create_payment_entry(**kwargs):
	try:
		doc = frappe.new_doc("Payment Entry")
		doc.update(kwargs)
		doc.save(ignore_permissions=True)
		frappe.db.commit()
		return {"status": "success", "message": "Payment Entry created successfully", "data": doc.as_dict()}
	except Exception as e:
		frappe.log_error(frappe.get_traceback(), "Payment Entry Creation Error")
		return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def update_payment_entry(name, **kwargs):
	try:
		if frappe.db.exists("Payment Entry", name):
			doc = frappe.get_doc("Payment Entry", name)
			doc.update(kwargs)
			doc.save(ignore_permissions=True)
			frappe.db.commit()
			return {
				"status": "success",
				"message": "Payment Entry updated successfully",
				"data": doc.as_dict(),
			}
		return {"status": "error", "message": f"Payment Entry {name} not found"}, 404
	except Exception as e:
		frappe.log_error(frappe.get_traceback(), "Payment Entry Update Error")
		return {"status": "error", "message": str(e)}, 500


@frappe.whitelist()
def delete_payment_entry(name):
	try:
		if frappe.db.exists("Payment Entry", name):
			frappe.delete_doc("Payment Entry", name, ignore_permissions=True)
			frappe.db.commit()
			return {"status": "success", "message": "Payment Entry deleted successfully"}
		return {"status": "error", "message": f"Payment Entry {name} not found"}, 404
	except Exception as e:
		frappe.log_error(frappe.get_traceback(), "Payment Entry Deletion Error")
		return {"status": "error", "message": str(e)}, 500
