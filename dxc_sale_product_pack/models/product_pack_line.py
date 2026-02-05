from odoo import fields, models


class ProductPack(models.Model):
    _inherit = "product.pack.line"

    def _get_pack_line_price(self, pricelist, quantity, uom=None, date=False, **kwargs):
        """ override method"""
        self.ensure_one()
        if self.product_id._is_pack_to_be_handled():
            price = pricelist._get_product_price(
                self.product_id, quantity, uom=uom, date=date, **kwargs
            )
        else:
            price = pricelist._compute_price_rule(
                self.product_id, quantity, uom=uom, date=date, **kwargs
            )[self.product_id.id][0]
        line_qty = self.quantity
        if kwargs.get("pack_child_line_ids"):
            for sale_line in kwargs.get("pack_child_line_ids"):
                if sale_line.product_id.id == self.product_id.id:
                    line_qty = sale_line.product_uom_qty
        return (price * line_qty) * (1 - self.sale_discount / 100.0)
