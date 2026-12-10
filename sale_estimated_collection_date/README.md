# Sale Estimated Collection Date

This module adds an estimated collection date to sales orders and uses it as a commercial control field.

## What it does

- Adds the `Estimated collection date` field to the sales order form, next to
  the quotation validity date.
- Prevents order confirmation when that field is empty.
- Adds views to review orders by that date: an estimated collection calendar,
  a list view with the date as an optional column and a search filter to group
  orders by estimated collection month.
- Adds the `Calendario cobros estimados` menu entry under `Sales > Orders`.

## Usage

1. Go to *Sales > Orders > Quotations* and open a quotation.
2. Set the *Fecha estimada de cobro* (estimated collection date).
3. Confirm the quotation. Orders without an estimated collection date cannot be
   confirmed.
4. Go to *Sales > Orders > Calendario cobros estimados* to see the pending
   orders (with an estimated collection date and not yet invoiced) in a
   calendar grouped by month. Switch to list view to see the *Fecha estimada de
   cobro* column of that action.

## Odoo 18 notes

- The calendar view no longer accepts the `quick_add` attribute (removed in
  Odoo 17); the equivalent in Odoo 18 is `quick_create`, which this module sets
  to `False` so events cannot be created by clicking on the calendar.
- `sale.order.analytic_account_id` was removed from core (analytic
  distribution now lives on the order lines), so the estimated collection list
  view no longer adds an *Analytic Account* column. Use the standard analytic
  distribution of the order lines instead.
