# Copyright 2026
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

from odoo import Command
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestProductFormViewFix(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.template_form_view = cls.env.ref("product.product_template_only_form_view")
        cls.single_variant_template = cls.env["product.template"].create(
            {"name": "Single variant product"}
        )
        attribute = cls.env["product.attribute"].create(
            {
                "name": "Color",
                "value_ids": [
                    Command.create({"name": "Red"}),
                    Command.create({"name": "Blue"}),
                ],
            }
        )
        cls.multi_variant_template = cls.env["product.template"].create(
            {
                "name": "Multi variant product",
                "attribute_line_ids": [
                    Command.create(
                        {
                            "attribute_id": attribute.id,
                            "value_ids": [Command.set(attribute.value_ids.ids)],
                        }
                    )
                ],
            }
        )

    def test_single_variant_formview_id(self):
        """A single variant product opens the product template form view."""
        product = self.single_variant_template.product_variant_id
        self.assertEqual(product.product_tmpl_id.product_variant_count, 1)
        self.assertEqual(product.get_formview_id(), self.template_form_view.id)

    def test_single_variant_formview_action(self):
        product = self.single_variant_template.product_variant_id
        action = product.get_formview_action()
        self.assertEqual(action["res_model"], "product.template")
        self.assertEqual(action["res_id"], self.single_variant_template.id)
        self.assertEqual(action["views"], [(self.template_form_view.id, "form")])
        self.assertEqual(action["view_id"], self.template_form_view.id)

    def test_multi_variant_keeps_product_view(self):
        """A multi variant product keeps the standard product.product view."""
        product = self.multi_variant_template.product_variant_ids[0]
        self.assertEqual(product.product_tmpl_id.product_variant_count, 2)
        self.assertFalse(product.get_formview_id())
        action = product.get_formview_action()
        self.assertEqual(action["res_model"], "product.product")
        self.assertEqual(action["res_id"], product.id)
        self.assertEqual(action["views"], [(False, "form")])
