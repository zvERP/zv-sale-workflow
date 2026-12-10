# Copyright 2026
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestSaleOrderSalespersonPhone(TransactionCase):
    PHONE = "+34 600 111 222"

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.salesperson = cls.env["res.users"].create(
            {"name": "Salesperson With Phone", "login": "salesperson_with_phone"}
        )
        cls.employee = cls.env["hr.employee"].create(
            {
                "name": "Salesperson With Phone",
                "user_id": cls.salesperson.id,
                "mobile_phone": cls.PHONE,
            }
        )
        cls.salesperson_without_phone = cls.env["res.users"].create(
            {"name": "Salesperson Without Phone", "login": "salesperson_no_phone"}
        )
        cls.partner = cls.env["res.partner"].create({"name": "Report Customer"})
        cls.order = cls.env["sale.order"].create(
            {"partner_id": cls.partner.id, "user_id": cls.salesperson.id}
        )

    def _render_sale_order_report(self, order=None):
        order = order or self.order
        html, report_type = self.env["ir.actions.report"]._render_qweb_html(
            "sale.action_report_saleorder", order.ids
        )
        self.assertEqual(report_type, "html")
        return html.decode() if isinstance(html, bytes) else html

    def test_show_salesperson_phone_defaults_to_false(self):
        self.assertFalse(self.order.show_salesperson_phone)

    def test_salesperson_phone_hidden_when_option_disabled(self):
        html = self._render_sale_order_report()

        self.assertIn("Salesperson:", html)
        self.assertIn(self.salesperson.name, html)
        self.assertNotIn(self.PHONE, html)

    def test_salesperson_phone_shown_when_option_enabled(self):
        self.order.show_salesperson_phone = True

        html = self._render_sale_order_report()

        self.assertIn("Salesperson:", html)
        self.assertIn(self.salesperson.name, html)
        self.assertIn(self.PHONE, html)

    def test_salesperson_phone_not_shown_without_employee(self):
        order = self.env["sale.order"].create(
            {
                "partner_id": self.partner.id,
                "user_id": self.salesperson_without_phone.id,
                "show_salesperson_phone": True,
            }
        )

        html = self._render_sale_order_report(order)

        self.assertIn(self.salesperson_without_phone.name, html)
        self.assertNotIn(self.PHONE, html)

    def test_show_salesperson_phone_on_sale_order_form(self):
        form_view = self.env.ref("sale.view_order_form")
        arch = self.env["sale.order"].get_views([(form_view.id, "form")])["views"][
            "form"
        ]["arch"]

        self.assertIn('name="show_salesperson_phone"', arch)
