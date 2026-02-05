# Copyright 2025 Eezee-IT (<https://www.eezee-it.com>)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl.html).
{
    "name": "Eezee Product Pack Sale",
    "version": "19.0.1.0.02",
    "category": "Sales",
    "summary": "This module add some improvements on sell product packs",
    "website": "https://eezee-it.com",
    "author": "Eezee-It",
    "license": "AGPL-3",
    "depends": [
        "sale_management",
        "account",
        "product_pack"
    ],
    "data": [
        "views/sale_order_view.xml",
        "views/report_invoice.xml",
    ],
    "installable": True,
    "application": False,
}
