from odoo import models, fields

class AccountAccount(models.Model):
    _inherit = 'account.account'

    niif_code = fields.Char(string='Código NIIF', help='Código de cuenta bajo la normativa NIIF (IFRS).')
    niif_description = fields.Char(string='Descripción NIIF', help='Nombre de la cuenta bajo la normativa NIIF.')
