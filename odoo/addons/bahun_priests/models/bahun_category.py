from odoo import fields, models


class BahunCategory(models.Model):
    _name = "bahun.category"
    _description = "Ceremony Category"
    _order = "sequence, name"

    name = fields.Char(required=True, translate=True)
    code = fields.Char(
        required=True,
        help="Short identifier used in URLs and tags, e.g. 'marriage', 'bratabandha'.",
    )
    sequence = fields.Integer(default=10)
    description = fields.Text(translate=True)
    image = fields.Image(max_width=512, max_height=512)
    active = fields.Boolean(default=True)
    color = fields.Integer()

    _sql_constraints = [
        ("code_unique", "UNIQUE(code)", "Category code must be unique."),
    ]
