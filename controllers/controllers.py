# from odoo import http


# class FrikizoneEventos(http.Controller):
#     @http.route('/frikizone_eventos/frikizone_eventos', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/frikizone_eventos/frikizone_eventos/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('frikizone_eventos.listing', {
#             'root': '/frikizone_eventos/frikizone_eventos',
#             'objects': http.request.env['frikizone_eventos.frikizone_eventos'].search([]),
#         })

#     @http.route('/frikizone_eventos/frikizone_eventos/objects/<model("frikizone_eventos.frikizone_eventos"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('frikizone_eventos.object', {
#             'object': obj
#         })

