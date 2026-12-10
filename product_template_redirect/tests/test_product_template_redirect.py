# Copyright 2026
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests import TransactionCase


class TestProductTemplateRedirect(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner = cls.env["res.partner"].create({"name": "Redirect Customer"})
        cls.product = cls.env["product.product"].create(
            {"name": "Redirect Product", "type": "consu"}
        )

    def test_redirect_is_enabled_for_sale_and_invoice_documents(self):
        product_model = self.env["product.product"]

        for source_model in (
            "sale.order",
            "sale.order.line",
            "account.move",
            "account.move.line",
        ):
            with self.subTest(source_model=source_model):
                self.assertTrue(
                    product_model.with_context(
                        params={"model": source_model}
                    )._must_open_product_template()
                )

    def test_redirect_is_disabled_outside_supported_documents(self):
        product_model = self.env["product.product"]

        self.assertFalse(product_model._must_open_product_template())
        self.assertFalse(
            product_model.with_context(
                params={"model": "purchase.order"}
            )._must_open_product_template()
        )

    def test_explicit_context_still_enables_redirect(self):
        product_model = self.env["product.product"].with_context(
            open_product_template_from_document=True
        )

        self.assertTrue(product_model._must_open_product_template())

    def test_product_opened_from_sale_order_line_opens_the_template(self):
        order = self.env["sale.order"].create(
            {
                "partner_id": self.partner.id,
                "order_line": [
                    (0, 0, {"product_id": self.product.id, "product_uom_qty": 1})
                ],
            }
        )
        line = order.order_line

        action = line.product_id.with_context(
            params={"model": "sale.order.line"}
        ).get_formview_action()

        self.assertEqual(action["res_model"], "product.template")
        self.assertEqual(action["res_id"], self.product.product_tmpl_id.id)

    def test_product_opened_from_invoice_line_opens_the_template(self):
        move = self.env["account.move"].create(
            {
                "move_type": "out_invoice",
                "partner_id": self.partner.id,
                "invoice_line_ids": [
                    (
                        0,
                        0,
                        {
                            "product_id": self.product.id,
                            "quantity": 1,
                            "price_unit": 100.0,
                        },
                    )
                ],
            }
        )
        line = move.invoice_line_ids

        action = line.product_id.with_context(
            params={"model": "account.move.line"}
        ).get_formview_action()

        self.assertEqual(action["res_model"], "product.template")
        self.assertEqual(action["res_id"], self.product.product_tmpl_id.id)

    def test_explicit_context_opens_the_template(self):
        action = self.product.with_context(
            open_product_template_from_document=True
        ).get_formview_action()

        self.assertEqual(action["res_model"], "product.template")
        self.assertEqual(action["res_id"], self.product.product_tmpl_id.id)

    def test_product_opened_elsewhere_opens_the_variant(self):
        action = self.product.with_context(
            params={"model": "purchase.order"}
        ).get_formview_action()

        self.assertEqual(action["res_model"], "product.product")
        self.assertEqual(action["res_id"], self.product.id)
