// Copyright (c) 2025, bhushan barbuddhe and contributors
// For license information, please see license.txt

frappe.ui.form.on("Airline", {
	refresh(frm) {
		if (frm.doc.website) {
			let website_url = frm.doc.website;
			if (!website_url.match(/^https?:\/\//)) {
				website_url = "http://" + website_url;
			}
			frm.add_web_link(website_url, __("View Website"));
		}
	},
});
