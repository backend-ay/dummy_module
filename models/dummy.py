from odoo import fields, models


class DummyRecord(models.Model):
    _name = "dummy.record"
    _description = "Dummy Record"

    name = fields.Char(required=True)
    active = fields.Boolean(default=True)
    notes = fields.Text()