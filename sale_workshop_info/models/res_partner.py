# Copyright 2026
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, fields, models


class ResPartnerMatricula(models.Model):
    _name = "res.partner.matricula"
    _description = "License Plate"

    name = fields.Char(string="License Plate")
    brand_model = fields.Char(string="Brand/Model")
    partner_id = fields.Many2one(
        "res.partner",
        string="Owner",
        required=True,
        ondelete="cascade",
    )

    @api.depends("name", "brand_model")
    def _compute_display_name(self):
        for record in self:
            label = record.name or ""
            if record.brand_model:
                label = f"{label} - {record.brand_model}"
            record.display_name = label


class ResPartner(models.Model):
    _inherit = "res.partner"

    matricula_ids = fields.One2many(
        "res.partner.matricula",
        "partner_id",
        string="License Plates",
    )
