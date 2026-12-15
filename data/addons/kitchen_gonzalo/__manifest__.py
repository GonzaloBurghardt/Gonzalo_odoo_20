{
    'name': "Cocina",

    'summary': "Pequeña cocina para que sergio llene su barriga",

    'description': """
Hola Sergio, pasa y mira el contenido de esta cocina tan maravillosa que preparé para ti
    """,

    'author': "My Company",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/20.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',
    'license': 'LGPL-3',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.access.csv',
        'views/dish_views.xml',
        'views/category_views.xml',
        'views/menu_views.xml',
        'views/ingredient_views.xml',
        'views/menu.xml',
    ],

    'application': True,
    'sequence': '-2'
}

