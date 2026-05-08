{
    "name": "Bahun Baje — Priests",
    "version": "17.0.1.0.0",
    "summary": "Priest profiles, ceremony categories, pricing and availability",
    "description": """
Bahun Baje — Priests
====================
Foundation module for the Bahun Baje platform. Provides:

* Priest profiles (linked to res.partner)
* Ceremony categories (Bratabandha, Marriage, Puja, Shraddha, ...)
* Per-category pricing and hourly rate
* Availability calendar
""",
    "author": "Bahun Baje",
    "website": "https://bahun-baje.local",
    "category": "Services",
    "license": "LGPL-3",
    "depends": ["base", "mail", "contacts"],
    "data": [
        "security/ir.model.access.csv",
        "data/bahun_category_data.xml",
        "views/bahun_category_views.xml",
        "views/bahun_priest_views.xml",
        "views/bahun_availability_views.xml",
        "views/menus.xml",
    ],
    "installable": True,
    "application": True,
}
