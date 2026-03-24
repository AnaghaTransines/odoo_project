from odoo import models,fields

class ResUser(models.Model):
    _inherit="res.partner"
    
    block_customer=fields.Boolean(string="Block Customer")
    
    
    