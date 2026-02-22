from odoo import models, fields, api

class Evento(models.Model):
    _name = 'frikizone.evento'
    _description = 'Evento Friki'

    # Char
    name = fields.Char(string='Nombre del evento', required=True)
    
    # Date
    fecha = fields.Date(string='Fecha del evento')
    
    # Selection
    tipo = fields.Selection([
        ('torneo', 'Torneo'),
        ('exposicion', 'Exposición'),
        ('charla', 'Charla'),
        ('cosplay', 'Concurso Cosplay'),
    ], string='Tipo de evento')
    
    # Integer
    aforo = fields.Integer(string='Aforo máximo')
    
    # Boolean
    activo = fields.Boolean(string='Activo', default=True)
    
    # Binary (imagen)
    imagen = fields.Binary(string='Imagen del evento')
    
    # Many2one a categoría
    categoria_id = fields.Many2one(
        'frikizone.categoria_evento',
        string='Categoría'
    )
    
    # One2many a asistentes
    asistente_ids = fields.One2many(
        'frikizone.asistente',
        'evento_id',
        string='Asistentes'
    )
    
    # Campo calculado: plazas libres
    plazas_libres = fields.Integer(
        string='Plazas libres',
        compute='_compute_plazas_libres',
        store=True
    )

    @api.depends('aforo', 'asistente_ids')
    def _compute_plazas_libres(self):
        for record in self:
            record.plazas_libres = record.aforo - len(record.asistente_ids)