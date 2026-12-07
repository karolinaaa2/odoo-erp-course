{
    'name': 'Бібліотека / прокат',
    'version': '19.0.1.0.0',
    'category': 'Services',
    'summary': 'Облік книжок, примірників, читачів і видач',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/book_views.xml',
        'views/copy_views.xml',
        'views/member_views.xml',
        'views/loan_views.xml',
    ],
    'demo': [
        'demo/library_demo.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}