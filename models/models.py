# from odoo import models, fields, api


# class frikizone_eventos(models.Model):
#     _name = 'frikizone_eventos.frikizone_eventos'
#     _description = 'frikizone_eventos.frikizone_eventos'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

