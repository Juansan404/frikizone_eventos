from odoo import models, fields

class CategoriaEvento(models.Model):
    _name = 'frikizone.categoria_evento'
    _description = 'Categoría de Evento Friki'

    name = fields.Char(string='Nombre', required=True)
    descripcion = fields.Text(string='Descripción')
    evento_ids = fields.One2many(
        'frikizone.evento',
        'categoria_id',
        string='Eventos'
    )