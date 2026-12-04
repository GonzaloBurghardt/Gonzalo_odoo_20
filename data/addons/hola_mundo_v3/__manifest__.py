# __manifest__.py
{
    'name': "Hola Mundo V3",
    'summary': "Módulo creado con scaffold",
    'description': """
        Módulo de ejemplo creado automáticamente con scaffold
    """,
    'author': "Tu Nombre",
    'category': 'Tools',
    'version': '3.0',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.access.csv',
        'views/views.xml',
        'views/templates.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'application': True,
}
