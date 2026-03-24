from odoo import models,fields,api

class HospitalAppointments(models.Model):
    _name="hospital.appointments"
    _description="Appointments"
    _rec_name="patient_name"
    _order="appointment_number desc"
    _inherit=['mail.thread','mail.activity.mixin']
   
   
    
    appointment_number=fields.Char(string="Appointment Number",readonly=True,copy=False,default='New',required=True)
    patient_name=fields.Many2one("hospital.patient",string="Patient",required=True)
    department=fields.Many2one("hospital.department",string="Department")
    appointment_datetime=fields.Datetime(string="Appointment Date&time",required=True)
    state=fields.Selection(selection=[('draft','Draft'),
                                      ('confirmed','Confirmed'),
                                      ('in consultation','In Consultation'),
                                      ('completed','Completed'),
                                      ('cancelled','Cancelled'),
                                      ('invoiced','Invoiced')],string="State",default='draft')
    age=fields.Integer(string="Age",related='patient_name.age',readonly=True,store=True)
    gender=fields.Selection(string="Gender",related='patient_name.gender')
    blood_group=fields.Selection(string="BloodGroup",related='patient_name.blood_group')
    doctor_id=fields.Many2one('res.users',string="Doctor")
    consultation_fee_product_id=fields.Many2one('product.product')
    fee_price=fields.Float(string="Fee",readonly=True,related='consultation_fee_product_id.list_price')
    invoice_id=fields.Many2one('account.move',string="Invoice",readonly=True)
    
    
    

    # sequence number in appointment
    @api.model_create_multi
    def create(self,vals_list):
        for record in vals_list:
            if record.get('appointment_number','New')=='New':
                code=self.env['ir.sequence'].next_by_code('appointmentseq')
                record['appointment_number']=code
        res=super().create(vals_list)
        return res
    
    # confirm button
    
    def action_confirm(self):
        for record in self:
            record.state='confirmed'
    # cancel button
            
    def action_cancel(self):
        for record in self:
            record.state='cancelled'
    
    # start consultation buttom
            
    def action_start_consultation(self):
        for record in self:
            record.state='in consultation'
            
        
            
    # complete button
            
    def action_complete(self):
        for record in self:
            record.state='completed'
            
    def completed(self):
        for record in self:
            record.state='completed'
            
    
    
    
    # invoice creation admission
    def action_create_invoice(self):
        for record in self:
            product=self.env.ref('hospital_management.consultation_fee')
            invoice=self.env['account.move'].create({
                'move_type':'out_invoice',
                'partner_id':self.patient_name.patient_name.id,
                'invoice_line_ids':[(0,0,{
                    'product_id':product.id
                })],
            }) 
                
            record.state="invoiced"
                    
               
            return{
                'type':'ir.actions.act_window',
                'name':'Invoice',
                'res_model':'account.move',
                'view_mode':'form',
                'res_id':invoice.id,
            }  
            
    
    
            
    
    
    
    
    
   
    
                
                
   
                             
                
            
            
            
            
    
            
   
            
            
    