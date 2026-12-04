# from odoo import http


# class KitchenGonzalo(http.Controller):
#     @http.route('/kitchen_gonzalo/kitchen_gonzalo', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/kitchen_gonzalo/kitchen_gonzalo/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('kitchen_gonzalo.listing', {
#             'root': '/kitchen_gonzalo/kitchen_gonzalo',
#             'objects': http.request.env['kitchen_gonzalo.kitchen_gonzalo'].search([]),
#         })

#     @http.route('/kitchen_gonzalo/kitchen_gonzalo/objects/<model("kitchen_gonzalo.kitchen_gonzalo"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('kitchen_gonzalo.object', {
#             'object': obj
#         })

