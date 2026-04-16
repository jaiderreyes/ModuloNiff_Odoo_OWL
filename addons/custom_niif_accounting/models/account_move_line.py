from odoo import models, fields, api

class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    niif_code = fields.Char(related='account_id.niif_code', string='Código NIIF', store=True, readonly=True)
    niif_description = fields.Char(related='account_id.niif_description', string='Descripción NIIF', store=True, readonly=True)

    @api.model
    def get_niif_report_data(self):
        self.env.cr.execute("""
            SELECT 
                aml.niif_code AS code, 
                MAX(aml.niif_description) AS name, 
                SUM(aml.debit) AS debit, 
                SUM(aml.credit) AS credit, 
                SUM(aml.balance) AS balance
            FROM account_move_line aml
            JOIN account_move am ON aml.move_id = am.id
            WHERE aml.niif_code IS NOT NULL
              AND am.state = 'posted'
            GROUP BY aml.niif_code
            ORDER BY aml.niif_code
        """)
        return self.env.cr.dictfetchall()
