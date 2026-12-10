# extended_description

Adds an **Extended Description** to products and inserts it automatically as a
note line on the sales orders that sell them.

## Usage

1. Open a product (*Sales > Products > Products*) and fill in the **Extended
   Description** field, shown next to the barcode.
2. Add that product to a sales order. Every sales order line created for it is
   followed by a *Note* line containing the extended description of the product
   template.

The description is defined on the product template and is shared, read-only,
with all its variants. Lines of type *Note* are never given an extended
description note themselves, so creating one manually does not add another one.

## Odoo 18 notes

- `sale.order.line.create()` is now overridden with `@api.model_create_multi`,
  as Odoo requires since 17.0 (decorating a `create()` override with
  `@api.model` raises a `DeprecationWarning`). The behaviour is unchanged: one
  note line is created per product line, including when several lines are
  created in a single batch.
- Note lines still use `display_type = "line_note"`, which Odoo 18 keeps as is;
  no core feature replaces this module.
