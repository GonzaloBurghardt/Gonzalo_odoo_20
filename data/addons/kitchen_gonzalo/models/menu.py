from odoo import models, fields, api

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

    total_price = fields.Float(
        string="Precio total",
        compute="_compute_total_price",
        store=True,
        help="Precio total del menú calculado a partir de los platos que lo componen"
    )

    @api.depends('dish_ids.final_price')
    def _compute_total_price(self):
        for menu in self:
            prices = menu.dish_ids.mapped('final_price')
            menu.total_price = sum(prices)
