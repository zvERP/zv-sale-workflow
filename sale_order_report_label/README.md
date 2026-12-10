# Sale Order Report Label

This module lets users manually override the sales order report header text in specific cases.

## What it does

- Adds an editable field on the order to define an alternative report title.
- If the field is empty, the PDF keeps the standard Odoo title.
- If the field has a value, it replaces the normal header text before the order number.

## Odoo 18 notes

Since 17.0 the sales order report no longer hardcodes the title as an `<h2>` block.
It defines the `layout_document_title` variable inside
`sale.report_saleorder_document`, and `web.external_layout` renders it as the
report heading. The module therefore replaces the `layout_document_title`
definition instead of the old `<h2 class="mt-4">` element; the behaviour seen by
the user (custom label before the order number, standard title when the field is
empty, "Pro-Forma Invoice" for proforma orders) is unchanged.
