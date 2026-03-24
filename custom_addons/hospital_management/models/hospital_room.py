from odoo import models,fields

class Rooms(models.Model):
    _name="hospital.room"
    _description="Room"
    _rec_name="room_name"
    _inherit=['mail.thread','mail.activity.mixin']
    
    room_name=fields.Char(string="Room name",required=True,tracking=True)
    room_type=fields.Selection(selection=[('single','Single'),('shared','Shared'),('icu','ICU')],string="Room type")
    room_status=fields.Selection(selection=[('available','Available'),
                                            ('occupied','Occupied')],string="Room status",default="available")
    room_price_perday=fields.Float(string="Room Price")
    notes=fields.Text(string="Notes")
    
    
    
     