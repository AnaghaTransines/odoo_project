from odoo import models,fields

class Departments(models.Model):
    _name="hospital.department"
    _description="Department"
    _rec_name="name"
    _inherit=['mail.thread','mail.activity.mixin']
        
    code=fields.Char(string="Code",required=True)
    name=fields.Char(string="Department Name",required=True)
    dept_type=fields.Selection(selection=[('opd','OPD'),('ipd','IPD'),('both','Both')],string="Type")
        
    _unique_code=models.Constraint('UNIQUE(code)','Department code must be unique')
        
