# Product Template Redirect

This module makes Odoo open the product template directly when a product is
opened from sales or invoices.

## What it does

- Extends `product.product.get_formview_action()`: when a product variant is
  opened from a sales order, a sales order line, an invoice or a journal item,
  the returned action opens the related `product.template` form instead of the
  variant form.
- The source document is detected from the `params.model` value that the web
  client puts in the context when a record is restored from the URL
  (`sale.order`, `sale.order.line`, `account.move`, `account.move.line`). The
  explicit `open_product_template_from_document` context key enables the
  redirection too, so other modules or button contexts can force it.
- Anywhere else the standard Odoo behaviour is kept and the product variant
  form is opened.

## Notes for 18.0

Nothing in core Odoo 18 replaces this behaviour: `get_formview_action()` still
returns the variant form by default and the web client still passes the URL
`params` in the context of the "open record" action of a many2one field (it is
only stripped when an action id or xmlid is loaded). The module therefore
works unchanged on 18.0; only its tests were extended to cover the returned
action.
