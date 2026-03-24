from odoo import models,fields,api
from datetime import date
from odoo.exceptions import ValidationError


class SaleOrder(models.Model):
    _inherit="sale.order"
    
    customer_phonenum=fields.Char(string="Phone Number",related='partner_id.phone')
    total_quantity=fields.Integer(string="Total Quantity")
    repeat_customer=fields.Boolean(string="Repeat Customer")
    confirmed_order_count=fields.Integer(string="Confirmed order count",compute='_compute_confirmed_count')
    

    # total quanity
    @api.onchange('order_line')
    def _onchange_total_qty(self):
            print(self)
            total=0
            for order in self.order_line:
                total+=order.product_uom_qty
            self.total_quantity=total
            
    
    
    
    # order date
    def action_confirm(self):
        for i in self:
            if i.date_order and  i.date_order.date()<date.today():
                raise ValidationError("If the order date is earlier than today")
        
                
    
            # repeat customer
            name=self.env['sale.order'].search_count([('partner_id','=',i.partner_id.id),('state','in',['sale','done'])])
            if name:
                i.repeat_customer=True
            else:
                i.repeat_customer=False
        
                
    
            # blocked customer
            if self.partner_id.block_customer:
                raise ValidationError("This customer is blocked customer")
        return super().action_confirm()
            
    
                
                
                
        
    # smart button
    def _compute_confirmed_count(self):
        for i in self:
            i.confirmed_order_count=self.env['sale.order'].search_count([('partner_id','=',i.partner_id.id),('state','=','sale')])
            
    def action_confirmed_view(self):
        return{
            'type':'ir.actions.act_window',
            'name':'Confirmed order',
            'res_model':'sale.order',
            'view_mode':'list,form',
            'domain':[
                ('partner_id','=',self.partner_id.id),
                ('state','=','sale')
            ],
        }
        
                
    
    
    
            
    
    
   
                
                
                
    
        
    

                
                
        
            
            
            
            
    
    
    
        
                
            