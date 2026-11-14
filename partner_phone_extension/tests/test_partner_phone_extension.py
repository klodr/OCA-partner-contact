# Copyright 2026 Altixia (https://altixia.com)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).

from lxml import etree

from odoo.tests.common import TransactionCase


class TestPartnerPhoneExtension(TransactionCase):
    def test_phone_extension_stored(self):
        partner = self.env["res.partner"].create(
            {"name": "Ext Test", "phone_extension": "123"}
        )
        self.assertEqual(partner.phone_extension, "123")

    def test_views(self):
        """The extension follows the phone on the partner, its contact card and its
        contact form."""
        arch = self.env["res.partner"].get_view(
            self.env.ref("base.view_partner_form").id, "form"
        )["arch"]
        form = etree.fromstring(arch)
        for chemin in (
            "/form/sheet//field[@name='phone_extension']",
            "//field[@name='child_ids']/kanban//field[@name='phone_extension']",
            "//field[@name='child_ids']/form//field[@name='phone_extension']",
        ):
            self.assertTrue(form.xpath(chemin), chemin)
