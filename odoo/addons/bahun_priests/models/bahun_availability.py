from odoo import api, fields, models
from odoo.exceptions import ValidationError


class BahunAvailability(models.Model):
    _name = "bahun.availability"
    _description = "Priest Availability Slot"
    _order = "start_datetime"
    _rec_name = "display_name"

    priest_id = fields.Many2one(
        "bahun.priest", required=True, ondelete="cascade", index=True
    )
    start_datetime = fields.Datetime(required=True)
    end_datetime = fields.Datetime(required=True)
    status = fields.Selection(
        [
            ("available", "Available"),
            ("blocked", "Blocked"),
            ("booked", "Booked"),
        ],
        default="available",
        required=True,
        index=True,
    )
    note = fields.Char()
    display_name = fields.Char(compute="_compute_display_name", store=True)

    @api.depends("priest_id.name", "start_datetime", "end_datetime", "status")
    def _compute_display_name(self):
        for rec in self:
            if rec.start_datetime and rec.end_datetime:
                rec.display_name = (
                    f"{rec.priest_id.name or ''} "
                    f"{rec.start_datetime:%Y-%m-%d %H:%M}–"
                    f"{rec.end_datetime:%H:%M} ({rec.status})"
                )
            else:
                rec.display_name = rec.priest_id.name or ""

    @api.constrains("start_datetime", "end_datetime")
    def _check_range(self):
        for rec in self:
            if rec.end_datetime <= rec.start_datetime:
                raise ValidationError("End time must be after start time.")
