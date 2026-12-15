from odoo import models, fields, api

class Category(models.Model):
    _name = 'kitchen_gonzalo.category'
    _description = 'Categoría de platos'

    name = fields.Char(string= "Nombre")

    dish_ids = fields.One2many(
        'kitchen_gonzalo.dish',
        'category_id',
        string="Platos",
        help="Platos que pertenecen a esta categoría"
    )



