# Copyright 2026
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, models
from odoo.osv import expression

POSITIVE_NAME_SEARCH_OPERATORS = {"=", "ilike", "=ilike", "like", "=like"}


class ProductTemplate(models.Model):
    _inherit = "product.template"

    @api.model
    def name_search(self, name="", args=None, operator="ilike", limit=100):
        """Return only exact internal-reference matches when they exist.

        ``product.product`` already behaves this way in core, but
        ``product.template`` (the product selector shown on sales order lines)
        only performs an ``ilike`` search on its display name.
        """
        if name and operator in POSITIVE_NAME_SEARCH_OPERATORS:
            domain = expression.AND([args or [], [("default_code", "=", name)]])
            exact_templates = self.search_fetch(domain, ["display_name"], limit=limit)
            if exact_templates:
                return [
                    (template.id, template.display_name)
                    for template in exact_templates.sudo()
                ]

        return super().name_search(
            name=name,
            args=args,
            operator=operator,
            limit=limit,
        )
