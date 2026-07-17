# -*- coding: utf-8 -*-
from odoo.tests import tagged
from odoo.tests.common import SavepointCase


@tagged("-at_install", "post_install")
class TestProductBomPriceRollup(SavepointCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.uom_unit = cls.env.ref("uom.product_uom_unit")

    def _create_product(self, name, price=0.0):
        template = self.env["product.template"].create(
            {
                "name": name,
                "detailed_type": "product",
                "uom_id": self.uom_unit.id,
                "uom_po_id": self.uom_unit.id,
                "list_price": price,
            }
        )
        return template, template.product_variant_id

    def _create_bom(self, parent_template, component_lines):
        return self.env["mrp.bom"].create(
            {
                "product_tmpl_id": parent_template.id,
                "product_qty": 1.0,
                "product_uom_id": self.uom_unit.id,
                "bom_line_ids": [
                    (
                        0,
                        0,
                        {
                            "product_id": component_variant.id,
                            "product_qty": qty,
                            "product_uom_id": self.uom_unit.id,
                        },
                    )
                    for component_variant, qty in component_lines
                ],
            }
        )

    def test_variant_price_write_rolls_up_to_direct_parent(self):
        _, component_variant = self._create_product("Component", 0.0)
        parent_template, _ = self._create_product("Parent", 0.0)
        self._create_bom(parent_template, [(component_variant, 2.0)])

        component_variant.write({"lst_price": 10.0})

        self.assertAlmostEqual(parent_template.list_price, 20.0)

    def test_template_price_write_rolls_up_to_direct_parent(self):
        component_template, component_variant = self._create_product(
            "Template Component",
            0.0,
        )
        parent_template, _ = self._create_product("Template Parent", 0.0)
        self._create_bom(parent_template, [(component_variant, 4.0)])

        component_template.write({"list_price": 7.5})

        self.assertAlmostEqual(parent_template.list_price, 30.0)

    def test_price_rollup_propagates_through_multiple_levels(self):
        _, component_variant = self._create_product("Leaf Component", 0.0)
        middle_template, middle_variant = self._create_product("Middle", 0.0)
        top_template, _ = self._create_product("Top", 0.0)
        self._create_bom(middle_template, [(component_variant, 3.0)])
        self._create_bom(top_template, [(middle_variant, 2.0)])

        component_variant.write({"lst_price": 5.0})

        self.assertAlmostEqual(middle_template.list_price, 15.0)
        self.assertAlmostEqual(top_template.list_price, 30.0)
