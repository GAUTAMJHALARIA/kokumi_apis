frappe.pages['test'].on_page_load = function (wrapper) {
    var page = frappe.ui.make_app_page({
        parent: wrapper,
        title: 'Vue Test',
        single_column: true
    });

    // Wrapper for Vue App
    $(wrapper).find('.layout-main-section').append('<div id="vue-test-app"></div>');

    // Load Styles
    frappe.require('/assets/kokumi_apis/frontend/index.css');

    // Load Vue App Bundle (as Module)
    // We check if it's already loaded to avoid duplicates if user navigates away and back?
    // But module scripts execute once usually if src is same? 
    // Actually, for a desk page, we might want to ensure it re-mounts?
    // Vue mount logic in main.js runs immediately. 
    // If main.js is already loaded by browser, appending it again might not re-run top-level code depending on browser.
    // But for a dummy test, let's just append.

    if (!document.getElementById('vue-frontend-script')) {
        let script = document.createElement('script');
        script.id = 'vue-frontend-script';
        script.type = 'module';
        script.src = '/assets/kokumi_apis/frontend/main.js';
        document.body.appendChild(script);
    }
}
