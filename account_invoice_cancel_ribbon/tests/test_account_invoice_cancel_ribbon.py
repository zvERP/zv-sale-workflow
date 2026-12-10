# Copyright 2026
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import Command
from odoo.tests import TransactionCase, tagged

RIBBON_TEXT = "ANULADA"


@tagged("post_install", "-at_install")
class TestAccountInvoiceCancelRibbon(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner = cls.env["res.partner"].create({"name": "Ribbon Customer"})
        cls.product = cls.env["product.product"].create(
            {
                "name": "Ribbon Product",
                "list_price": 100.0,
                "taxes_id": [Command.clear()],
                "supplier_taxes_id": [Command.clear()],
            }
        )

    def _create_move(self, move_type="out_invoice"):
        partner = (
            self.partner
            if move_type.startswith("out_")
            else self.env["res.partner"].create({"name": "Ribbon Vendor"})
        )
        return self.env["account.move"].create(
            {
                "move_type": move_type,
                "partner_id": partner.id,
                "invoice_line_ids": [
                    Command.create(
                        {
                            "product_id": self.product.id,
                            "quantity": 1.0,
                            "price_unit": 100.0,
                        }
                    )
                ],
            }
        )

    def _render_invoice_report(self, moves):
        """Render the standard invoice PDF report as HTML."""
        html = self.env["ir.actions.report"]._render_qweb_html(
            "account.account_invoices", moves.ids
        )[0]
        if isinstance(html, bytes):
            html = html.decode()
        return html

    def test_ribbon_rendered_on_cancelled_invoice(self):
        """A cancelled customer invoice shows the red ribbon."""
        invoice = self._create_move()
        invoice.button_cancel()
        self.assertEqual(invoice.state, "cancel")
        html = self._render_invoice_report(invoice)
        self.assertIn(RIBBON_TEXT, html)
        # The marker must be inserted once, not once per matched node.
        self.assertEqual(html.count(RIBBON_TEXT), 1)

    def test_ribbon_rendered_on_cancelled_vendor_bill(self):
        """A cancelled vendor bill shows the red ribbon too."""
        bill = self._create_move(move_type="in_invoice")
        bill.button_cancel()
        self.assertEqual(bill.state, "cancel")
        self.assertIn(RIBBON_TEXT, self._render_invoice_report(bill))

    def test_no_ribbon_on_draft_invoice(self):
        """A draft invoice is not marked as cancelled."""
        invoice = self._create_move()
        self.assertEqual(invoice.state, "draft")
        self.assertNotIn(RIBBON_TEXT, self._render_invoice_report(invoice))

    def test_no_ribbon_on_posted_invoice(self):
        """A posted invoice is not marked as cancelled."""
        invoice = self._create_move()
        invoice.action_post()
        self.assertEqual(invoice.state, "posted")
        self.assertNotIn(RIBBON_TEXT, self._render_invoice_report(invoice))

    def test_ribbon_rendered_on_cancelled_posted_invoice(self):
        """Cancelling a posted invoice also marks its PDF."""
        invoice = self._create_move()
        invoice.action_post()
        invoice.button_cancel()
        self.assertEqual(invoice.state, "cancel")
        self.assertIn(RIBBON_TEXT, self._render_invoice_report(invoice))
