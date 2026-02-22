from odoo import models, fields

class ResPartner(models.Model):
    _inherit = 'res.partner'

    es_coleccionista = fields.Boolean(string='Es coleccionista')
    categoria_favorita_id = fields.Many2one(
        'frikizone.categoria_evento',
        string='Categoría favorita'
    )
    notas_friki = fields.Text(string='Notas de intereses')