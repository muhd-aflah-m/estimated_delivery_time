/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.PincodeCheck = publicWidget.Widget.extend({
    selector: '.sdm_pincode_check',
    events: {
        'click #check_pincode_btn': '_onCheckPincode',
    },

    start: function () {
        console.log("PincodeCheck widget started on selector:", this.selector);
        return this._super.apply(this, arguments);
    },

    _onCheckPincode: function (ev) {
        console.log("Check button clicked");
        var pincode = this.$('#pincode_input').val();
        var productId = this.$('#product_id').val();
        var resultDiv = this.$('#pincode_result');

        console.log("Pincode:", pincode, "Product ID:", productId);

        if (!pincode) {
            resultDiv.text("Please enter a pincode.").css('color', 'red');
            return;
        }

        resultDiv.text("Checking...").css('color', 'blue');

        // Use standard fetch API
        fetch('/shop/check_pincode?pincode=' + encodeURIComponent(pincode) + '&product_id=' + encodeURIComponent(productId))
            .then(response => {
                if (!response.ok) {
                    throw new Error('Network response was not ok');
                }
                return response.json();
            })
            .then(result => {
                console.log("Pincode check result:", result);
                if (result.found) {
                    resultDiv.text("Delivery in " + result.delivery_days + " days.").css('color', 'green');
                } else {
                    resultDiv.text("Delivery not available for this pincode.").css('color', 'red');
                }
            })
            .catch(error => {
                console.error("Error checking pincode:", error);
                resultDiv.text("An error occurred. Please try again.").css('color', 'red');
            });
    },
});
