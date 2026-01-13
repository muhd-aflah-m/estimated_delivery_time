from odoo import models, fields

class PincodeDelivery(models.Model):
    _name = 'sdm.pincode.delivery'
    _description = 'Pincode Delivery Configuration'
    _rec_name = 'pincode'

    pincode = fields.Char(string='Pincode', required=True, unique=True)
    delivery_days = fields.Integer(string='Delivery Days', required=True, default=1)
