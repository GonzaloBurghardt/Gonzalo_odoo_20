# from odoo import http


# class TasksGonzalo(http.Controller):
#     @http.route('/tasks_gonzalo/tasks_gonzalo', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/tasks_gonzalo/tasks_gonzalo/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('tasks_gonzalo.listing', {
#             'root': '/tasks_gonzalo/tasks_gonzalo',
#             'objects': http.request.env['tasks_gonzalo.tasks_gonzalo'].search([]),
#         })

#     @http.route('/tasks_gonzalo/tasks_gonzalo/objects/<model("tasks_gonzalo.tasks_gonzalo"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('tasks_gonzalo.object', {
#             'object': obj
#         })

