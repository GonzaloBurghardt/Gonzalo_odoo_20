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

    code = fields.Char(
            string="Código",
            compute="_compute_code",
            help="Código generado automáticamente para el plato")

    price_with_vat = fields.Float(
        string="Precio con IVA",
        compute="_compute_price_with_vat",
        help="Precio del plato con el IVA incluido"
    )

    discount = fields.Float(
        string="Descuento (%)",
        help="Descuento aplicado al plato en porcentaje"
    )

    final_price = fields.Float(
        string="Precio final",
        compute="_compute_final_price",
        store=True,
        help="Precio final del plato después de aplicar el descuento"
    )
    
    
    @api.depends('category_id.name')
    def _compute_code(self):
        for dish in self:
            if not dish._origin.id:
                dish.code = False
            elif not dish.category_id:
                dish.code = "TSK_" + str(dish._origin.id)
            else:
                dish.code = dish.category_id.name[:3].upper() + "_" + str(dish._origin.id)

    @api.depends('price')
    def _compute_price_with_vat(self):
        for dish in self:
            if dish.price:
                dish.price_with_vat = dish.price * 1.10
            else:
                dish.price_with_vat = 0.0


    @api.depends('price', 'discount')
    def _compute_final_price(self):
        for dish in self:
            if dish.price:
                dish.final_price = dish.price * (1 - dish.discount / 100)
            else:
                dish.final_price = 0.0

