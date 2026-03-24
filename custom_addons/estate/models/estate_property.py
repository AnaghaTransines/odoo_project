from odoo import models, fields,api

class EstateProperty(models.Model):
    _name = "estate.property"
    _description = "Estate Property"

    name = fields.Char(string="Property Name", required=True)
    description = fields.Text(string="Description")
    price=fields.Float(string="Selling Price")
    address=fields.Char(string="Address")
    property_type_id=fields.Many2one("estate.property.type",string="Type name")
    tag_id=fields.Many2many("estate.property.tag",string="Tags")
    customer_id=fields.Many2one("estate.property.customer",string="Customer")
    area=fields.Float(string="Area")
    price_per_sqft=fields.Float(string="Price per sqft")
    total_price=fields.Float(string="Total price",compute="_compute_total_price",store=True)

    @api.depends("area","price_per_sqft")
    def _compute_total_price(self):
        for record in self:
            record.total_price=record.area*record.price_per_sqft

    @api.onchange("name")
    def _onchange_name(self):
        if self.name:
            self.name=self.name.upper()



    


class EstatePropertyType(models.Model):
    _name="estate.property.type"
    _description="Estate Property Type"

    name=fields.Char(string="Type name",required=True)
    active=fields.Boolean(default=True)



class EstatePropertyTag(models.Model):
    _name="estate.property.tag"
    _description="EState Property Tag"

    name=fields.Char(string="Tags",required=True)


class EstateCustomer(models.Model):
    _name="estate.property.customer"
    _description="Estate customer"

    name=fields.Char(string="Customer Name",required=True)
    phone_num=fields.Char(string="Phone number",size=10)
    property_id=fields.One2many("estate.property","customer_id",string="Property Name")
    
