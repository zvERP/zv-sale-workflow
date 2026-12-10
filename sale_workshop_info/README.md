# Sale Workshop Info

This module adds workshop information to quotations, sales orders, and invoices for businesses that work with vehicles.

## What it does

- Adds fields such as license plate, brand or model, and kilometers to sales orders and invoices.
- Lets users manage license plates linked to customers.
- Copies the information from the order to the invoice when it is created.
- Shows that data in printed sales and invoice reports.

## Odoo 18 notes

- License plates are shown as `<plate> - <brand/model>` through the standard
  `display_name` field. The `name_get()` override of previous versions does not
  exist in Odoo 18, so the label is built by `_compute_display_name()` instead;
  the visible result is the same.
- Picking a license plate on a sales order fills the plate and, when it is
  still empty, the brand/model. Besides the form onchange, this also happens
  now when the order is written from code (imports, wizards or other modules),
  which previously kept the plate empty.
- The proforma report is `sale.action_report_pro_forma_invoice` in Odoo 18
  (it was `sale.action_report_pro_forma` before); the workshop block is printed
  by the same templates, so nothing changes for the user.
