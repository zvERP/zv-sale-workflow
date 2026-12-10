from odoo import api, fields, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    extended_description = fields.Text()


class ProductProduct(models.Model):
    _inherit = "product.product"

    extended_description = fields.Text(
        related="product_tmpl_id.extended_description",
        string="Extended Description",
        store=True,
    )


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    @api.model_create_multi
    def create(self, vals_list):
        sale_order_lines = super().create(vals_list)
        for sale_order_line in sale_order_lines:
            if sale_order_line.product_id:
                product_template = sale_order_line.product_id.product_tmpl_id
                if product_template.extended_description:
                    self.env["sale.order.line"].create(
                        {
                            "order_id": sale_order_line.order_id.id,
                            "display_type": "line_note",
                            "name": product_template.extended_description,
                        }
                    )
        return sale_order_lines
