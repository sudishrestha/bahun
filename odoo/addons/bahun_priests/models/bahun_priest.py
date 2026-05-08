from odoo import api, fields, models


class BahunPriest(models.Model):
    _name = "bahun.priest"
    _description = "Priest (Pandit / Bahun / Gurju)"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "name"

    name = fields.Char(required=True, tracking=True)
    partner_id = fields.Many2one(
        "res.partner",
        string="Contact",
        ondelete="restrict",
        help="Underlying contact record. Created automatically if left empty.",
    )
    user_id = fields.Many2one(
        "res.users",
        string="Login",
        help="Optional login for the priest to manage their own profile.",
    )

    bio = fields.Text()
    image = fields.Image(max_width=1024, max_height=1024)
    phone = fields.Char(related="partner_id.phone", readonly=False, store=True)
    email = fields.Char(related="partner_id.email", readonly=False, store=True)

    verified = fields.Boolean(tracking=True)
    active = fields.Boolean(default=True)

    hourly_rate = fields.Monetary(currency_field="currency_id", tracking=True)
    currency_id = fields.Many2one(
        "res.currency",
        default=lambda self: self.env.company.currency_id,
        required=True,
    )

    category_ids = fields.Many2many(
        "bahun.category",
        string="Categories",
        help="Ceremony categories this priest performs.",
    )
    pricing_ids = fields.One2many(
        "bahun.priest.pricing",
        "priest_id",
        string="Per-category Pricing",
    )
    availability_ids = fields.One2many(
        "bahun.availability",
        "priest_id",
        string="Availability",
    )

    location_lat = fields.Float(string="Latitude", digits=(10, 6))
    location_lng = fields.Float(string="Longitude", digits=(10, 6))
    city = fields.Char(related="partner_id.city", readonly=False, store=True)

    rating_avg = fields.Float(string="Average Rating", digits=(2, 1), readonly=True)
    booking_count = fields.Integer(readonly=True)

    @api.model_create_multi
    def create(self, vals_list):
        Partner = self.env["res.partner"]
        for vals in vals_list:
            if not vals.get("partner_id"):
                vals["partner_id"] = Partner.create(
                    {"name": vals.get("name", "Priest")}
                ).id
        return super().create(vals_list)
