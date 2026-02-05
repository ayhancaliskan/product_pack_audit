# Copyright 2025 Eezee-IT (<https://www.eezee-it.com>)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl.html).
from odoo import api, fields, models


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    hide_product_pack_component = fields.Boolean(related="order_id.hide_product_pack_component", store=True,
                                                 string="Hide line")

    def _prepare_invoice_line(self, **optional_values):
        self.ensure_one()
        vals = super()._prepare_invoice_line(**optional_values)
        if self.hide_product_pack_component and self.pack_parent_line_id:
            vals.update({"hide_product_pack_component": self.hide_product_pack_component})
        return vals

    @api.constrains("price_unit")
    def _constraint_unit_price_change(self):
        for line in self:
            if line.pack_parent_line_id and not line.pack_modifiable:
                line.price_unit = 0.0
        # self.order_id.action_update_prices()

    @api.onchange(
        "product_id",
        "product_uom",
        "discount",
        "name",
        "tax_id",
    )
    def check_pack_line_modify(self):
        """Do not let to edit a sale order line if this one belongs to pack"""
        super().check_pack_line_modify()

    def _get_pricelist_price(self):
        """Compute the price given by the pricelist for the given line information.

        :return: the product sales price in the order currency (without taxes)
        :rtype: float
        """
        price = super()._get_pricelist_price()

        if self.product_id.product_tmpl_id._is_pack_to_be_handled():
            price = self.order_id.pricelist_id._get_product_price(
                product=self.product_id.product_tmpl_id, quantity=1.0, pack_child_line_ids=self.pack_child_line_ids
            )
        return price
