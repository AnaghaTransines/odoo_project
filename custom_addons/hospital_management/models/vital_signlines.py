from odoo import fields,models

class PatientVitalSignLines(models.Model):
    _name="vital.signlines"
    _description="Patient Vital Signlines"
    
    date_time=fields.Datetime(string="Date Time",default=fields.Datetime.now)
    temperature=fields.Float(string="Temperature(F/C)")
    pulse=fields.Integer(string="Pulse(BPM)")
    bp=fields.Char(string="Blood Pressure(mmHg)")
    spo2=fields.Float(string="SpO2(%)")
    notes=fields.Text(string="Notes")
    admission_id=fields.Many2one("hospital.admission")