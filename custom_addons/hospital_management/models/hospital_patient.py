from odoo import models,fields,api
from  datetime import date

class HospitalPatient(models.Model):
    _name="hospital.patient"
    _description="Hospital Patient"
    _rec_name="patient_name"
    _order='patient_number desc'
    _inherit=['mail.thread','mail.activity.mixin']
    _inherits={'res.partner':'patient_name'}
    
    
    patient_name=fields.Many2one('res.partner',required=True,ondelete='cascade')
    patient_number=fields.Char(string="Patient Number",readonly=True,copy=False,default='New')
    gender=fields.Selection(selection=[('male','Male'),('female','Female'),('other','Other')],string="Gender",required=True)
    dob=fields.Date(string="Date Of Birth",required=True)
    age=fields.Integer(string="Age",compute="_compute_age",store=True)
    blood_group=fields.Selection(selection=[('a+','A+'),
                                  ('a-','A-'),
                                  ('b+','B+'),
                                  ('b-','B-'),
                                  ('ab+','AB+'),
                                  ('ab-','AB-'),
                                  ('o+','O+'),
                                  ('o-','O-')],string="Blood Group",required=True)
    mobile_num=fields.Char(string="Mobile number")
    email=fields.Char(string="Email")
    state=fields.Selection(selection=[('draft','Draft'),
                                      ('progress','Progress'),
                                      ('done','Done')],string="State")
    appointment_count=fields.Integer(string="Appointment count",compute='_compute_appointment_count')
    admission_count=fields.Integer(string="Admission count",compute='_compute_admission_count')
    
    
    
    
    
    
    
    # age calculation
    @api.depends("dob")
    def _compute_age(self):
        today=date.today()
        for i in self:
            # print(self)
            if i.dob:
                i.age=today.year-i.dob.year-((today.month,today.day)<(i.dob.month,i.dob.day))
            else:
                i.age=0
    
   
    
    # patient sequence number
    @api.model_create_multi
    def create(self,vals_list):
        for i in vals_list:
            if i.get('patient_number','New')=='New':
                code=self.env['ir.sequence'].next_by_code('patientseq')
                i['patient_number']=code
        res=super().create(vals_list)
        return res
    
    
    # appointment smartbutton
   
    def _compute_appointment_count(self):
        for i in self:
            i.appointment_count=self.env['hospital.appointments'].search_count([('patient_name','=',i.id)])
            
            
    # smart button appointments
    def action_view_appointments(self):
        return{
            'type':'ir.actions.act_window',
            'name':'Appointments',
            'res_model':'hospital.appointments',
            'view_mode':'list,form',
            'domain':[('patient_name','=',self.id)],
           }
        
    
    
        # smart button admission
    def _compute_admission_count(self):
        for i in self:
            i.admission_count=self.env['hospital.admission'].search_count([('patient','=',i.id)])
    


    def action_view_admission(self):
        # self.ensure_one()
        return{
            'type':'ir.actions.act_window',
            'name':'Patient',
            'res_model':'hospital.admission',
            'view_mode':'list,form',
            'domain':[('patient','=',self.id)],
        }
        

    