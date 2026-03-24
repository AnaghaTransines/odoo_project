{
    'name':'Hospital Management',
    'version':'1.0',
    'depends':['base','mail','product','account','portal',],
    'data':[
        'security/ir.model.access.csv',
        'security/groups.xml',
        'security/record_rule_appointment.xml',
        'security/record_rule_admission.xml',
        'data/hospital_sequence.xml',
        'data/appointment_sequence.xml',
        'data/admission_sequence.xml',
        'data/consultation_product.xml',
        'data/email_template.xml',
        'data/cron_email_template.xml',
        'views/hospital_patient.xml',
        'views/department.xml',
        'views/room.xml',
        'views/appointments.xml',
        'views/doctor.xml',
        'views/admission.xml',
        'views/portal_templates.xml',
        'report/ir_actions_report.xml',
        'report/admission_report.xml',
        'wizard/appointment_wizard_view.xml',
        'report/appointment_wizard_report.xml',
        'report/ir_actions_report_appointmentwizard.xml',
        
        
        ],
    
        'assets':{
            'web.assets_backend':[
                'hospital_management/static/src/js/action_manager.js',
            ],
            
            'web.assets_frontend':[
                'hospital_management/static/src/img/rfq.svg',
            ],
        },
    'installable':True,
    'application':True,
}