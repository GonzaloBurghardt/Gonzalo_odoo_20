from odoo import models, fields, api

class Ingredient(models.Model):
    _name = 'kitchen_gonzalo.ingredient'
    _description = 'Ingrediente de los platos'

    name = fields.Char(string= "Nombre")
    description = fields.Text(string= "Descripción")

    is_allergen = fields.Boolean(
        string= "Es alérgeno",
        help="Indica si el ingrediente es un alérgeno"
    )

    dish_ids = fields.Many2many(
        'kitchen_gonzalo.dish',
        string="Platos",
        help="Platos que contienen este ingrediente"
    )



