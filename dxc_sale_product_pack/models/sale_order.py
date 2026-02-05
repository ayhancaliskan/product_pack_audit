# Copyright 2025 Eezee-IT (<https://www.eezee-it.com>)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl.html).
from odoo import api, fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    hide_product_pack_component = fields.Boolean(string="Hide all components")

    def _get_order_lines_to_report(self):
        order_lines = super()._get_order_lines_to_report()
        return order_lines.filtered(lambda line: not line.hide_product_pack_component or not line.pack_parent_line_id)

    def _prepare_invoice(self):
        self.ensure_one()
        values = super()._prepare_invoice()
        values.update({"hide_product_pack_component": self.hide_product_pack_component})
        return values
