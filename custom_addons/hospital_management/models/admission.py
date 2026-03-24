from odoo import models,fields,api
from datetime import date


class Admmission(models.Model):
    _name="hospital.admission"
    _description="Admission"
    _rec_name="admission_number"
    _order="admission_number desc"
    _inherit=['mail.thread','mail.activity.mixin']
    

    admission_number=fields.Char(string="Admission Number",readonly=True,copy=False,default='New',required=True)
    patient=fields.Many2one("hospital.patient",string="Patient",required=True)
    doctor=fields.Many2one('res.users',string="Doctor")
    admission_datetime=fields.Datetime(string="Admission date&time",default=fields.Datetime.now,readonly=True)
    expetcted_discharge_date=fields.Date(string="Expected Discharge Date")
    room=fields.Many2one("hospital.room",string="Room")
    
    primary_diagnosis=fields.Text(string="Primary Diagnosis")
    notes=fields.Text(string="Notes")
    state=fields.Selection(selection=[('draft','Draft'),
                                      ('admittted','Admitted'),
                                      ('transferred','Transferred'),
                                      ('discharged','Discharged'),
                                      ('cancelled','Cancelled'),
                                      ('invoiced','Invoiced')],string="State",default="draft")
    discharge_datetime=fields.Datetime(string="Discharge date&time",required=True)
    vital_signlines_ids=fields.One2many("vital.signlines","admission_id")
    invoice_id=fields.Many2one('account.move',string="Invoice",readonly=True)
    total_amount=fields.Float(string="amount",compute='_compute_total_amount')
    
   
    
   
    
    
    
    @api.model_create_multi
    def create(self,vals_list):
        for record in vals_list:
            if record.get('admission_number','New')=='New':
                code=self.env['ir.sequence'].next_by_code('admissionseq')
                record['admission_number']=code
        res=super().create(vals_list)
        return res    
            
    
    
    @api.onchange('patient')
    def _onchange_patient(self):
        if self.patient:
            appointment=self.env['hospital.appointments'].search([('patient_name','=',self.patient.id)],order='appointment_datetime desc',limit=1)
            if appointment:
                self.doctor=appointment.doctor_id.id
        else:
            self.doctor=False
        
                
            
       
            
        
    
    def action_admit(self):
        for record in self:
            if record.room:
                record.room.room_status='occupied'
            record.state='admittted'
            
        
        activity=self.env['mail.activity'].create({
            'res_model_id':self.env['ir.model']._get_id('hospital.admission'),
            'res_id':record.id,
            'user_id':record.doctor.id,
            'date_deadline':fields.Date.today(),
            'summary':'Verify admission documents'
        })
        
    

    
    def action_discharge(self):
        for record in self:
            if record.room:
                record.room.room_status='available'
            record.state='discharged'
    
    
    def action_transfer(self):
        for record in self:
            if record.room:
                record.room.room_status='available'
            record.state='transferred'
            
            
            
        
    # create invoice
    def create_admission_invoice(self):
        for record in self:
            if record.discharge_datetime and record.admission_datetime:
                days=(self.discharge_datetime.date()-self.admission_datetime.date()).days or 1
               
                
            
            
                invoice=self.env['account.move'].create({
                    'move_type':'out_invoice',
                    'partner_id':self.patient.patient_name.id,
                    'invoice_line_ids':[(0,0,{
                        'name':record.room.room_name,
                        'quantity':days,
                        'price_unit':record.room.room_price_perday,
                    })],
                })
                
                self.state='invoiced'
                
        
                return{
                    'type':'ir.actions.act_window',
                    'name':'Invoice',
                    'res_model':'account.move',
                    'view_mode':'form',
                    'res_id':invoice.id,
                }
        
        
   
        
    
    
    # smart button invoice
    def action_view_invoice(self):
        return{
            'type':'ir.actions.act_window',
            'name':'invoices',
            'res_model':'account.move',
            'view_mode':'list,form',
            'domain':[('invoice_id','=',self.invoice_id.id)],
        }
        
        
   
        
    #email 
    def send_reminder_email(self):
        today=date.today()
        patients=self.search([
            ('expetcted_discharge_date','=',today),
            ('state','=','admittted')])
        template=self.env.ref('hospital_management.hospital_discharge_reminder')
        for patient in patients:
            template.send_mail(patient.id,force_send=True)
            
            
            
            
    @api.depends('room')
    def _compute_total_amount(self):
        for record in self:
            if record.state=="admittted":
                days=(self.expetcted_discharge_date.date-self.admission_datetime.date).days or 1
                record.total_amount=record.room.room_price_perday*days
                      
    
    
    
   

    
    
                
                
                
            
            
    
            
    
    
           
    
    
               
   
                
                
    
    