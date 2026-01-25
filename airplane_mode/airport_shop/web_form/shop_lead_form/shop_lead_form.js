frappe.ready(function() {
	// Pre-fill shop field from query parameter
	const urlParams = new URLSearchParams(window.location.search);
	const shopParam = urlParams.get('shop');
	
	if (shopParam && frappe.web_form) {
		frappe.web_form.set_value('shop', shopParam);
		frappe.web_form.set_df_property('shop', 'read_only', 1);
	}
})