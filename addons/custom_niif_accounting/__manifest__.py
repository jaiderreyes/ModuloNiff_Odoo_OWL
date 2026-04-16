{
    'name': 'Contabilidad NIIF - OWL Extension',
    'version': '17.0.1.0.0',
    'summary': 'Parametrización de Cuentas Contables NIIF y herencia de componentes con OWL',
    'author': 'Jaider Reyes',
    'category': 'Accounting',
    'depends': ['account', 'web'],
    'data': [
        'views/account_account_views.xml',
        'views/account_move_views.xml',
        'views/niif_report_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'custom_niif_accounting/static/src/js/niif_owl_patch.js',
            'custom_niif_accounting/static/src/js/niif_report.js',
            'custom_niif_accounting/static/src/xml/niif_report_templates.xml',
        ],
    },
    'installable': True,
    'application': False,
}
