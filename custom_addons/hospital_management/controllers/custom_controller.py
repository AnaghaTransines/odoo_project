from odoo import http
from odoo.http import request
from odoo.addons.portal.controllers.portal import CustomerPortal,pager
from datetime import datetime

class CustomPortalAppointment(CustomerPortal):
    def _prepare_home_portal_values(self,counters):
        values=super()._prepare_home_portal_values(counters)
        
        # user=request.env.user.partner_id
        if 'appointment_count' in counters:
            values['appointment_count'] = request.env['hospital.appointments']
        return values
        
        
        
    @http.route(['/my/appointments','/my/appointments/page/<int:page>'], type='http' , auth="user" , website=True)
    def portal_my_appointments(self,page=1):
        values=self._prepare_portal_layout_values()
        domain=[('doctor_id','=',request.env.user.id)]
        total=request.env['hospital.appointments'].search_count(domain)
        page_detail=pager(url='/my/appointments',total=total,page=page,step=10)
        appointments=request.env['hospital.appointments'].search(domain,limit=10,offset=page_detail['offset'])
        values.update({'appointments':appointments,'page_name':'appointments','pager':page_detail})
        return request.render("hospital_management.portal_appointments_list_view",values)
        
        
        
    @http.route(['/my/appointments/<int:appointment_id>'],type='http',auth="user",website=True)
    def portal__appointments_detail(self,appointment_id):
        appointment=request.env['hospital.appointments'].browse(appointment_id)
        if not appointment:
            return request.redirect('/my/appointments')
        values={'appointment':appointment,'page_name':'appointment_detail'}
        return request.render("hospital_management.portal_appointments_detail_view",values)
    
    
    @http.route(['/my/appointments/new'],type='http',auth="user",website="True")
    def portal_new_appointment(self):
        return request.render("hospital_management.appointment_form_template")
    
    @http.route(['/my/appointments/create'],type='http',auth="user",website=True,method=['POST'])
    def portal_create_appointment(self,**post):
        datetime=post.get('appointment_datetime')
        datetimeappoint=datetime.strptime(datetime,'%Y-%m-%d')