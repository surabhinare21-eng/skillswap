{
    'name': 'Skill Swap Platform',
    'version': '1.0',
    'summary': 'Platform for exchanging skills between users',
    'category': 'Productivity',
    'author': 'Surabhi Nare',
    'license': 'LGPL-3',

    'depends': [
        'base',
        'mail',
        'website',
        'portal',
        'web',
    ],

    'data': [
        'security/ir.model.access.csv',
        'views/profile_views.xml',
        'views/swap_request_views.xml',
        'views/feedback_views.xml',
        'views/skill_category_views.xml',
        'views/admin_views.xml',
        'views/menu_views.xml',
      
    ],

    'installable': True,
    'application': True,
    'auto_install': False,
}


