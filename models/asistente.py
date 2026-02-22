from odoo import models, fields

class Asistente(models.Model):
    _name = 'frikizone.asistente'
    _description = 'Asistente a Evento Friki'

    name = fields.Char(string='Nombre', required=True)
    email = fields.Char(string='Email')
    evento_id = fields.Many2one(
        'frikizone.evento',
        string='Evento',
        required=True
    )
    partner_id = fields.Many2one(
        'res.partner',
        string='Cliente vinculado'
    )