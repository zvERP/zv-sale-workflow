# Sale Order Salesperson Phone

This module allows showing the salesperson phone number on the sales order report.

## What it does

- Adds a field on the order to decide whether the salesperson phone number should be shown.
- Inherits the sales order report to include the mobile number of the employee linked to the salesperson user.
- If the option is not enabled or the salesperson has no mobile number, only the name is shown.

## Usage

1. Go to *Sales > Orders > Quotations* and open an order.
2. In the *Other Info* tab, next to the *Salesperson* field, tick *Show telephone*.
3. Print the quotation/order: the salesperson line shows the name followed by the
   work mobile of the employee linked to that user.

## Notes for Odoo 18

The salesperson mobile is read from `res.users.employee_id.mobile_phone` (the
"Work Mobile" of the employee linked to the salesperson), which is unchanged
from 16.0 and still exists in 18.0. Only the markup of the standard report
block changed in 18.0 (Bootstrap 5 and `t-field`), so the report inheritance
targets the salesperson cell of the `informations` row instead of its position
in the row, and re-renders it with `t-out`.
