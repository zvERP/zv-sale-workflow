from odoo import fields
from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestSaleEstimatedCollectionDate(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner = cls.env["res.partner"].create({"name": "Test Customer"})
        cls.product = cls.env["product.product"].create(
            {"name": "Test Product", "type": "consu"}
        )

    def _create_order(self, **vals):
        return self.env["sale.order"].create(
            {
                "partner_id": self.partner.id,
                "order_line": [
                    (
                        0,
                        0,
                        {
                            "product_id": self.product.id,
                            "product_uom_qty": 1,
                        },
                    )
                ],
                **vals,
            }
        )

    def test_estimated_collection_date_is_empty_by_default(self):
        order = self._create_order()

        self.assertFalse(order.estimated_collection_date)

    def test_confirm_requires_estimated_collection_date(self):
        order = self._create_order()

        with self.assertRaises(ValidationError):
            order.action_confirm()

        self.assertEqual(order.state, "draft")

    def test_confirm_with_estimated_collection_date(self):
        today = fields.Date.today()
        order = self._create_order(estimated_collection_date=today)

        order.action_confirm()

        self.assertEqual(order.state, "sale")
        self.assertEqual(order.estimated_collection_date, today)

    def test_calendar_action_is_available(self):
        action = self.env.ref(
            "sale_estimated_collection_date."
            "action_sale_order_estimated_collection_calendar"
        )

        self.assertEqual(action.res_model, "sale.order")
        self.assertIn("calendar", action.view_mode)
        self.assertEqual(action.view_id.type, "calendar")
        self.assertIn("estimated_collection_date", action.domain)

    def test_views_use_the_estimated_collection_date(self):
        form_view = self.env.ref("sale.view_order_form")
        calendar_view = self.env.ref(
            "sale_estimated_collection_date."
            "view_sale_order_estimated_collection_calendar"
        )
        list_view = self.env.ref(
            "sale_estimated_collection_date."
            "view_sale_order_estimated_collection_tree"
        )
        search_view = self.env.ref(
            "sale_estimated_collection_date."
            "view_sale_order_estimated_collection_search"
        )

        self.assertIn(
            'name="estimated_collection_date"',
            form_view.get_combined_arch(),
        )
        self.assertIn(
            'date_start="estimated_collection_date"',
            calendar_view.arch,
        )
        self.assertIn(
            'name="estimated_collection_date"',
            list_view.get_combined_arch(),
        )
        self.assertIn(
            "group_by_estimated_collection_month",
            search_view.get_combined_arch(),
        )

    def test_action_views_load(self):
        action = self.env.ref(
            "sale_estimated_collection_date."
            "action_sale_order_estimated_collection_calendar"
        )

        views = self.env["sale.order"].get_views(
            [
                (action.view_id.id, "calendar"),
                (action.search_view_id.id, "search"),
            ]
        )

        self.assertIn(
            'date_start="estimated_collection_date"',
            views["views"]["calendar"]["arch"],
        )
        self.assertIn(
            "group_by_estimated_collection_month",
            views["views"]["search"]["arch"],
        )
