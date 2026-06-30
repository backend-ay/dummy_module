{
    "name": "Dummy Module",
    "version": "17.0.1.0.0",
    "summary": "A simple installable dummy module for Odoo 17",
    "description": """
Dummy module used for testing deployments.
""",
    "author": "Your Name",
    "website": "https://example.com",
    "category": "Tools",
    "license": "LGPL-3",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "views/dummy_views.xml",
        "data/dummy_data.xml",
    ],
    "installable": True,
    "application": False,
}