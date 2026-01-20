frappe.pages['production-planning'].on_page_load = function (wrapper) {
    var page = frappe.ui.make_app_page({
        parent: wrapper,
        title: 'Production Planning',
        single_column: true
    });

    // Wrapper for Vue App
    $(wrapper).find('.layout-main-section').append('<div id="production-planning"></div>');

    // Load Styles
    frappe.require('/assets/kokumi_apis/frontend/index.css');


    // Load Vue App Bundle
    if (!document.getElementById('vue-production-planning-script')) {
        let script = document.createElement('script');
        script.id = 'vue-production-planning-script';
        script.type = 'module';
        script.src = '/assets/kokumi_apis/frontend/main.js';
        document.body.appendChild(script);
    }
}
