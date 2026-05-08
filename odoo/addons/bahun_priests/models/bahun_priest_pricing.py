from odoo import fields, models


class BahunPriestPricing(models.Model):
    _name = "bahun.priest.pricing"
    _description = "Priest Per-Category Pricing"
    _order = "priest_id, category_id"

    priest_id = fields.Many2one(
        "bahun.priest", required=True, ondelete="cascade", index=True
    )
    category_id = fields.Many2one(
        "bahun.category", required=True, ondelete="restrict"
    )
    price = fields.Monetary(currency_field="currency_id", required=True)
    currency_id = fields.Many2one(
        related="priest_id.currency_id", store=True, readonly=True
    )
    note = fields.Char()

    _sql_constraints = [
        (
            "priest_category_unique",
            "UNIQUE(priest_id, category_id)",
            "A priest can only have one price per category.",
        ),
    ]
