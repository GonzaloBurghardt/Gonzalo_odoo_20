from odoo import models, fields, api


class Dish(models.Model):
    _name = 'kitchen_gonzalo.dish'
    _description = 'Plato de la carta'

    name = fields.Char(string= "Nombre")
    description = fields.Text(string= "Descripción")
    price = fields.Float(string= "Precio")
    preparation_time = fields.Integer(string= "Tiempo de preparación (minutos)")
    available = fields.Boolean(string= "Disponible")

    category_id = fields.Many2one(
        'kitchen_gonzalo.category',
        string="Categoría",
        ondelete='set null',
        help="Categoría a la que pertenece este plato"
    )

    menu_ids = fields.Many2many(
        'kitchen_gonzalo.menu',
        string="Menús",
        help="Menús en los que se incluye este plato"
    )

    ingredient_ids = fields.Many2many(
        'kitchen_gonzalo.ingredient',
        string="Ingredientes",
        help="Ingredientes que se usan en este plato"
    )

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

class Menu(models.Model):
    _name = 'kitchen_gonzalo.menu'
    _description = 'Menú de la carta'

    name = fields.Char(string= "Nombre")
    description = fields.Text(string= "Descripción")

    menu_type = fields.Selection(
        string= "Tipo de menú",
        selection= [
            ('daily', 'Diario'),
            ('weekend', 'Fin de semana'),
            ('tasting', 'Degustación')
        ]
    )

    start_date = fields.Date(
        string= "Fecha de inicio",
        required= True,
    )

    end_date = fields.Date(
        string= "Fecha de fin",
    )

    is_active = fields.Boolean(
        string= "Activo",
        default= True,
        help="Indica si el menú está activo o no"
    )

    dish_ids = fields.Many2many(
        'kitchen_gonzalo.dish',
        string="Platos",
        help="Platos que pertenecen a este menú"
    )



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



