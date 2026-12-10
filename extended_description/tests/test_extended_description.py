# Copyright 2026
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestExtendedDescription(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner = cls.env["res.partner"].create(
            {"name": "Extended Description Customer"}
        )
        cls.template = cls.env["product.template"].create(
            {
                "name": "Product with extended description",
                "extended_description": "First note line\nSecond note line",
            }
        )
        cls.product = cls.template.product_variant_id
        cls.other_template = cls.env["product.template"].create(
            {"name": "Product without extended description"}
        )
        cls.other_product = cls.other_template.product_variant_id

    def _create_order(self, product):
        return self.env["sale.order"].create(
            {
                "partner_id": self.partner.id,
                "order_line": [(0, 0, {"product_id": product.id})],
            }
        )

    def _note_lines(self, order):
        return order.order_line.filtered(
            lambda line: line.display_type == "line_note"
        )

    def test_extended_description_is_shared_with_variants(self):
        self.assertEqual(
            self.product.extended_description,
            "First note line\nSecond note line",
        )
        self.template.extended_description = "Updated description"
        self.assertEqual(self.product.extended_description, "Updated description")
        variants = self.env["product.product"].search(
            [("extended_description", "=", "Updated description")]
        )
        self.assertEqual(variants, self.product)

    def test_line_note_added_for_product_with_extended_description(self):
        order = self._create_order(self.product)
        product_lines = order.order_line.filtered(lambda line: not line.display_type)
        note_lines = self._note_lines(order)
        self.assertEqual(len(product_lines), 1)
        self.assertEqual(len(note_lines), 1)
        self.assertEqual(note_lines.name, "First note line\nSecond note line")
        self.assertFalse(note_lines.product_id)

    def test_no_line_note_without_extended_description(self):
        order = self._create_order(self.other_product)
        self.assertFalse(self._note_lines(order))

    def test_create_in_batch_adds_one_note_per_product_line(self):
        order = self._create_order(self.other_product)
        self.env["sale.order.line"].create(
            [
                {"order_id": order.id, "product_id": self.product.id},
                {"order_id": order.id, "product_id": self.product.id},
            ]
        )
        note_lines = self._note_lines(order)
        self.assertEqual(len(note_lines), 2)
        self.assertEqual(
            set(note_lines.mapped("name")), {"First note line\nSecond note line"}
        )

    def test_manual_note_line_does_not_add_another_note(self):
        order = self._create_order(self.other_product)
        self.env["sale.order.line"].create(
            {
                "order_id": order.id,
                "display_type": "line_note",
                "name": "Manual note",
            }
        )
        note_lines = self._note_lines(order)
        self.assertEqual(len(note_lines), 1)
        self.assertEqual(note_lines.name, "Manual note")
