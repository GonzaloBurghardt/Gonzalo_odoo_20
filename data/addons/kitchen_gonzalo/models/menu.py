from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Menu(models.Model):
    _name = 'kitchen_gonzalo.menu'
    _description = 'Menú de la carta'

    _name_unique = models.Constraint(
        'UNIQUE(name)',
        "Ya existe un menú con ese nombre.")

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
        default=fields.Date.context_today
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

    user_id = fields.Many2one(
            'res.users',
            string="Responsable",
            default=lambda self: self.env.user,
            help="Persona responsable del menú")

    @api.depends('dish_ids.final_price')
    def _compute_total_price(self):
        for menu in self:
            prices = menu.dish_ids.mapped('final_price')
            menu.total_price = sum(prices)

    @api.constrains('start_date', 'end_date')
    def _check_dates(self):
        for menu in self:
            if menu.end_date and menu.end_date < menu.start_date:
                raise ValidationError(
                    "La fecha de fin del menú no puede ser anterior a la de inicio.")

    @api.constrains('is_active', 'dish_ids')
    def _check_active_menu(self):
        for menu in self:
            if menu.is_active and not menu.dish_ids:
                raise ValidationError(
                    "Un menú activo debe tener al menos un plato.")

    