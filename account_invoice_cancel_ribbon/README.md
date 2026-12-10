# Account Invoice Cancel Ribbon

This module adds a red `ANULADA` visual marker to the PDF of canceled invoices and refunds.

## What it does

- Inherits the standard Odoo invoice report.
- Shows a red ribbon in the top-right corner when the document is canceled.
- Applies to customer and vendor invoices and refunds.

## Odoo 18 note

The marker is inserted through an inherited view of
`account.report_invoice_document`, which is still the template rendered by the
standard *Invoice PDF* report and still contains the `div.page` container. The
module therefore works unchanged in 18.0; the only additions are automated
tests rendering the report for cancelled and non-cancelled documents.
