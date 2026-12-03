# -*- coding: utf-8 -*-
{
    'name': "Hospital Management",

    'summary': "Manage patients, doctors, appointments and prescriptions",

    'description': """
Hospital Management
===================
Manage hospital patients, doctors, appointments and prescriptions.
    """,

    'author': "Mohammed Maleab",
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