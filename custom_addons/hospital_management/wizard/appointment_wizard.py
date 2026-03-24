from odoo import models,fields
from odoo.exceptions import ValidationError
import io
import json
from datetime import datetime, date
from dateutil.rrule import rrule, DAILY
from odoo import fields, models
from odoo.exceptions import ValidationError
from odoo.tools import date_utils, json_default
try:
    from odoo.tools.misc import xlsxwriter
except ImportError:
    import xlsxwriter

class AppointmentWizard(models.TransientModel):
    _name="appointment.wizard"
    _description="Appointment Wizard"
    
    start_date=fields.Date(string="Start date")
    end_date=fields.Date(string="End date")
    patient_id=fields.Many2one('res.partner',string="Patient")
    doctor_id=fields.Many2one('res.users',string="Doctor")
    
    

        
    def action_print_appointments(self):
        
        domain=[]
        if self.start_date:
            domain.append(('appointment_datetime','>=',self.start_date))
            
        if self.end_date:
            domain.append(('appointment_datetime','<=',self.end_date))
            
        if self.patient_id:
            domain.append(('patient_name','=',self.patient_id.name))
            
        if self.doctor_id:
            domain.append(('doctor_id','=',self.doctor_id.name))
            
        appointments=self.env['hospital.appointments'].sudo().search(domain)
       
        
        appointment_list=[]
        for a in appointments:
            appointment_list.append({
                'patient':a.patient_name.name,
                'doctor':a.doctor_id.name,
                'date':a.appointment_datetime
            })
             
        data={
            'form':self.read()[0],
            'appointments':appointment_list,
        }
        
        return self.env.ref('hospital_management.report_appointment_view').report_action(self,data=data)
    
    
    
    # xlsx
    
    def action_print_xlsx(self):
        
     

       domain=[]

       if self.start_date:
        domain.append(('appointment_datetime','>=',self.start_date))

       if self.end_date:
        domain.append(('appointment_datetime','<=',self.end_date))

       if self.patient_id:
        domain.append(('patient_name','=',self.patient_id.id))

       if self.doctor_id:
        domain.append(('doctor_id','=',self.doctor_id.id))

       appointment=self.env['hospital.appointments'].sudo().search(domain)

       a1=[]
       for index,rec in enumerate(appointment,start=1):
        a2=[]
        a2.append(index)
        a2.append(rec.patient_name.name)
        a2.append(rec.doctor_id.name)
        a2.append(str(rec.appointment_datetime))
        a1.append(a2)

       data={
        'a1':a1,
        'start_date':str(self.start_date),
        'end_date':str(self.end_date),
        'patient_id':self.patient_id.name if self.patient_id else '',
        'doctor_id':self.doctor_id.name if self.doctor_id else '',
       }

       return{
        'type':'ir.actions.report',
        'data':{
            'model':'appointment.wizard',
            'options': json.dumps(data, default=json_default),
            'output_format': 'xlsx',
            'report_name': 'Appointment Report',
        },
        'report_type':'xlsx',
       }
        
        
    def get_xlsx_report(self,data,response):
        
        start_date=data['start_date']
        end_date=data['end_date']
        patient_id=data['patient_id']
        doctor_id=data['doctor_id']
        appoint=data['a1']
        
        
        appointment=self.env['hospital.appointments'].sudo().search([
                ('appointment_datetime','>=',start_date),
                ('appointment_datetime','<=',end_date),
                ('patient_name','=',patient_id),
                ('doctor_id','=',doctor_id)
                ])
        
        appointments=self.env['hospital.appointments'].search([])
    
        
        
        
       
        # docs=self.env.cr.dictfetchall()
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output,{'in_memory': True})
        sheet = workbook.add_worksheet('docs')
        
        sheet.set_column(2, 2, 15)
        sheet.set_column(3, 3, 15)
        sheet.set_column(5, 5, 15)
        sheet.set_column(6, 6, 15)
        sheet.set_column(7, 7, 15)
        
        
        
        
        
        border = workbook.add_format({'border': 1})
        head = workbook.add_format({'bold': True, 'font_size': 20, 'align': 'center'})
        date_size = workbook.add_format({'font_size': 10, 'bold': True, 'align': 'center'})
        sheet.merge_range('E5:K4', 'Appointment Report', head)
        sheet.merge_range('E11:H10', 'Start Date: ' + str(data['start_date']), date_size)
        sheet.merge_range('E13:H12', 'End Date: ' + str(data['end_date']) ,date_size)
        
        sheet.write('F15','Patient',border)
        sheet.write('G15','Doctor',border)
        sheet.merge_range('H15:I15','Appointment Date',border)
        
        
        if start_date and end_date:
            
            row=15
         

            for a in appointment:
               sheet.write(row,5,a.patient_name.name,border)
               sheet.write(row,6,a.doctor_id.name,border)
               sheet.merge_range(row,7,row,8,str(a.appointment_datetime),border)
               row += 1
                
            
            
        workbook.close()
        output.seek(0)
        response.stream.write(output.read())
        output.close()
        
        
        
        
        
            
       
    
    
    
    
    
    
    
    
    
    
    
    
    
    
   
        
           
    