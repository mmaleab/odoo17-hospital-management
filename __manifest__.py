# -*- coding: utf-8 -*-
{
    'name': "Hospital manger",

    'summary': "product for hospitals and patients",

    'description': """
     using this module for complete manange your hospital and get good reports
    """,

    'author': "maleab",
    'website': "https://www.maleab.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base', 'mail'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'security/security.xml',
        'data/data.xml',
        'wizards/add_appointment.xml',
        'views/templates.xml',
        'views/views.xml',
        'views/doctors.xml',
        'views/appointments.xml',
        'views/medicines.xml',
        'views/menus.xml'
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

