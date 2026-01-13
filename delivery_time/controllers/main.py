from odoo import http
from odoo.http import request
import json
import logging

class PincodeDeliveryController(http.Controller):

    @http.route('/shop/check_pincode', type='http', auth='public', website=True, methods=['GET'])
    def check_pincode(self, pincode=None, product_id=None, **kwargs):
        _logger = logging.getLogger(__name__)
        if not pincode:
            return request.make_response(json.dumps({'found': False}), headers=[('Content-Type', 'application/json')])
        
        pincode_record = request.env['sdm.pincode.delivery'].sudo().search([('pincode', '=', pincode)], limit=1)
        if pincode_record:
            days = pincode_record.delivery_days
            _logger.info(f"Pincode: {pincode}, Base Days: {days}, Product ID: {product_id}")
            
            if product_id:
                try:
                    # The product_id from the website template is usually the product.template ID
                    product = request.env['product.template'].sudo().browse(int(product_id))
                    if product.exists():
                        _logger.info(f"Product Template: {product.name}, Sale Delay: {product.sale_delay}")
                        days += int(product.sale_delay)
                except Exception as e:
                    _logger.error(f"Error fetching product: {e}")

            data = {
                'found': True,
                'delivery_days': days
            }
        else:
            data = {'found': False}

        return request.make_response(json.dumps(data), headers=[('Content-Type', 'application/json')])
