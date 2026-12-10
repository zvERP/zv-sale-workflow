# Product Form View Fix

This module adjusts product navigation so that, when a product has only one variant, Odoo opens the product template form instead of the variant form.

## What it does

- Extends `product.product`.
- Redirects form opening to `product.template` when the template has a single variant.
- Keeps the standard behavior when the product has multiple variants.

## Odoo 18 note

In Odoo 18 the sales order line already uses the product template selector
(`product_template_id`), so clicking the product of a sales order line opens
`product.template` without any help. This module still applies to every other
`product.product` field (stock moves, purchase lines, inventory adjustments,
...) and to the "Open document" / portal links built from
`get_formview_action()`, which continue to be resolved on `product.product`.
No code change was required for 18.0: `get_formview_id()` and
`get_formview_action()` keep the same signature and the
`product.product_template_only_form_view` view still exists.
