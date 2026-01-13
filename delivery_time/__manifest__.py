{
    'name': 'Estimated Delivery Time',
    'version': '18.0',
    'summary': 'Show delivery time on ecommerce website',
    'description': 'This module adds delivery time information to the default ecommerce website.',
    'category': 'Website',
    'author': 'Aflah',
    'depends': ['website_sale', 'sale_management', 'stock'],
    'data': [
        'security/ir.model.access.csv',
        'views/pincode_delivery_views.xml',
        'views/templates.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'delivery_time/static/src/js/pincode_check.js',
        ],
    },
    'installable': True,
    'application': False,
}
