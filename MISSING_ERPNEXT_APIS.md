# Missing ERPNext Doctype APIs in Kokumi_APIs Application

## Summary
- **Total ERPNext Doctypes Analyzed**: 508
- **Total Kokumi API Files**: 302
- **Total Missing Doctypes**: 262 (51.6%)

---

## Module-wise Missing APIs

### 1. ACCOUNTS (117 missing)
**Critical Missing Doctypes:**
- `account_closing_balance`
- `accounting_dimension`, `accounting_dimension_detail`, `accounting_dimension_filter`
- `accounting_period`
- `accounts_settings`
- `advance_payment_ledger_entry`
- `advance_taxes_and_charges`
- `bank_clearance`, `bank_clearance_detail`
- `bank_guarantee`
- `bank_reconciliation_tool`
- `bank_statement_import`
- `bank_transaction`, `bank_transaction_payments`
- `budget`, `budget_account`
- `cashier_closing`, `cashier_closing_payments`
- `chart_of_accounts_importer`
- `cheque_print_template`
- `closed_document`
- `dunning`, `dunning_letter_text`, `dunning_type`
- `exchange_rate_revaluation`, `exchange_rate_revaluation_account`
- `invoice_discounting`
- `opening_invoice_creation_tool`, `opening_invoice_creation_tool_item`
- `payment_entry`, `payment_entry_deduction`, `payment_entry_reference`
- `payment_ledger_entry`
- `payment_reconciliation`, `payment_reconciliation_allocation`, `payment_reconciliation_invoice`, `payment_reconciliation_payment`
- `period_closing_voucher`
- `pos_closing_entry`, `pos_closing_entry_detail`, `pos_closing_entry_taxes`
- `pos_invoice_merge_log`
- `pos_opening_entry`, `pos_opening_entry_detail`
- `pos_settings`
- `process_statement_of_accounts`, `process_statement_of_accounts_customer`
- `purchase_invoice_advance`
- `repost_accounting_ledger`, `repost_accounting_ledger_items`
- `repost_payment_ledger`, `repost_payment_ledger_items`
- `sales_invoice_advance`
- `share_balance`
- `share_transfer`
- `share_type`
- `shareholder`

### 2. STOCK (28 missing)
**Critical Missing Doctypes:**
- `bin`
- `closing_stock_balance`
- `delivery_settings`
- `delivery_stop`
- `delivery_trip`
- `inventory_dimension`
- `item_alternative`
- `item_manufacturer`
- `item_tax`
- `item_variant`
- `landed_cost_item`, `landed_cost_purchase_receipt`, `landed_cost_voucher`
- `packing_slip`, `packing_slip_item`
- `repost_item_valuation`
- `serial_and_batch_bundle`, `serial_and_batch_entry`
- `shipment`, `shipment_delivery_note`, `shipment_parcel`, `shipment_parcel_template`
- `stock_ledger_entry`
- `stock_reconciliation`, `stock_reconciliation_item`
- `stock_reposting_settings`
- `stock_reservation_entry`
- `stock_settings`
- `uom_category`
- `variant_field`

### 3. SELLING (5 missing)
- `installation_note`, `installation_note_item`
- `party_specific_item`
- `selling_settings`
- `sms_center`

### 4. BUYING (9 missing)
- `buying_settings`
- `supplier_scorecard` (and all related: criteria, period, scoring_criteria, scoring_standing, scoring_variable, standing, variable)

### 5. MANUFACTURING (8 missing)
- `bom_update_batch`, `bom_update_log`, `bom_update_tool`
- `bom_website_item`, `bom_website_operation`
- `downtime_entry`
- `manufacturing_settings`
- `production_plan_material_request_warehouse`

### 6. PROJECTS (4 missing)
- `activity_cost`
- `dependent_task`
- `project_update`
- `projects_settings`

### 7. CRM (15 missing)
- `appointment`, `appointment_booking_settings`, `appointment_booking_slots`
- `availability_of_slots`
- `competitor`, `competitor_detail`
- `contract`, `contract_fulfilment_checklist`, `contract_template`, `contract_template_fulfilment_terms`
- `crm_settings`
- `email_campaign`
- `lost_reason_detail`
- `opportunity_lost_reason`, `opportunity_lost_reason_detail`

### 8. SUPPORT (3 missing)
- `support_search_source`
- `support_settings`
- `warranty_claim`

### 9. ASSETS (18 missing)
**All Asset Management Features:**
- `asset_activity`
- `asset_capitalization` (and all related items)
- `asset_depreciation_schedule`
- `asset_maintenance` (and all related: log, task, team, team_member)
- `asset_movement`, `asset_movement_item`
- `asset_shift_allocation`, `asset_shift_factor`
- `asset_value_adjustment`
- `depreciation_schedule`
- `linked_location`

### 10. SETUP (16 missing)
- `authorization_control`, `authorization_rule`
- `currency_exchange`
- `email_digest`, `email_digest_recipient`
- `employee_group`, `employee_group_table`
- `global_defaults`
- `party_type`
- `quotation_lost_reason`, `quotation_lost_reason_detail`
- `transaction_deletion_record`, `transaction_deletion_record_item`
- `uom_conversion_factor`
- `vehicle`
- `website_item_group`

### 11. SUBCONTRACTING (1 missing)
- `subcontracting_bom`

### 12. UTILITIES (4 missing)
- `rename_tool`
- `sms_log`
- `video`, `video_settings`

### 13. REGIONAL (5 missing)
- `import_supplier_invoice`
- `lower_deduction_certificate`
- `south_africa_vat_settings`
- `uae_vat_account`, `uae_vat_settings`

### 14. ERPNEXT_INTEGRATIONS (1 missing)
- `plaid_settings`

### 15. QUALITY_MANAGEMENT (16 missing - ENTIRE MODULE)
**All Quality Management Features:**
- `non_conformance`
- `quality_action`, `quality_action_resolution`
- `quality_feedback`, `quality_feedback_parameter`, `quality_feedback_template`, `quality_feedback_template_parameter`
- `quality_goal`, `quality_goal_objective`
- `quality_meeting`, `quality_meeting_agenda`, `quality_meeting_minutes`
- `quality_procedure`, `quality_procedure_process`
- `quality_review`, `quality_review_objective`

### 16. MAINTENANCE (5 missing - ENTIRE MODULE)
- `maintenance_schedule`, `maintenance_schedule_detail`, `maintenance_schedule_item`
- `maintenance_visit`, `maintenance_visit_purpose`

### 17. TELEPHONY (5 missing - ENTIRE MODULE)
- `call_log`
- `incoming_call_handling_schedule`, `incoming_call_settings`
- `telephony_call_type`
- `voice_call_settings`

### 18. PORTAL (5 missing - ENTIRE MODULE)
- `homepage`, `homepage_section`, `homepage_section_card`
- `website_attribute`, `website_filter_field`

### 19. COMMUNICATION (2 missing - ENTIRE MODULE)
- `communication_medium`, `communication_medium_timeslot`

### 20. BULK_TRANSACTION (2 missing - ENTIRE MODULE)
- `bulk_transaction_log`, `bulk_transaction_log_detail`

### 21. EDI (2 missing - ENTIRE MODULE)
- `code_list`, `common_code`

---

## Priority Recommendations

### HIGH PRIORITY (Core Business Functions)
1. **Accounts Module** (117 missing):
   - Payment Entry & Payment Reconciliation
   - Bank Reconciliation & Bank Transactions
   - POS Closing/Opening Entries
   - Payment Ledger Entry
   - Accounting Dimensions
   - Period Closing Voucher

2. **Stock Module** (28 missing):
   - Stock Ledger Entry
   - Stock Reconciliation
   - Serial and Batch Bundle
   - Bin (Stock Balance)
   - Landed Cost Voucher
   - Delivery Trip & Delivery Stop

3. **Assets Module** (18 missing):
   - Asset Depreciation Schedule
   - Asset Maintenance (entire feature)
   - Asset Movement
   - Asset Capitalization

### MEDIUM PRIORITY (Extended Features)
4. **CRM Module** (15 missing):
   - Contract Management
   - Appointment Booking
   - Competitor Tracking

5. **Buying Module** (9 missing):
   - Supplier Scorecard (entire feature)

6. **Manufacturing Module** (8 missing):
   - BOM Update Tool
   - Downtime Entry

### LOW PRIORITY (Specialized/Optional Modules)
7. **Quality Management** (16 missing - entire module)
8. **Maintenance** (5 missing - entire module)
9. **Telephony** (5 missing - entire module)
10. **Portal** (5 missing - entire module)
11. **Regional** (5 missing - localization features)
12. **Utilities** (4 missing)

---

## Notes
- Some missing doctypes are child tables or configuration tables that may not need separate APIs
- Settings doctypes (e.g., `accounts_settings`, `stock_settings`) are typically accessed through the main module
- Consider whether all missing APIs are needed for your specific use case
- Some modules like Quality Management, Telephony, and Portal are completely missing and may not be required

