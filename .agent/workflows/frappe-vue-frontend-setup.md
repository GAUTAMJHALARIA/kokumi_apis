---
description: How to set up a Vue.js frontend in a Frappe app (HRMS architecture)
---

# Frappe Vue.js Frontend Setup - Memory Bank

## User Requirement

Integrate a custom Vue.js frontend (Production Planning UI from `kokumi-website`) into a Frappe application (`kokumi_apis`). The goal was to have a standalone SPA accessible via a dedicated route like `/planning`, similar to how `/hrms` works in the Frappe HRMS app.

---

## Issues Faced & Resolutions

### Issue 1: Vue Router Conflict with Frappe Desk Pages

**Problem:** Initially tried to embed Vue app inside Frappe Desk Page (at `/app/production-planning`). Vue Router's `createWebHistory` conflicted with Frappe's routing, causing redirect loops.

**Attempted Solutions:**

- Changed from `createWebHistory` to `createWebHashHistory` → Partially worked but not ideal
- Removed Vue Router entirely → App didn't render due to component dependencies

**Resolution:** Abandoned Desk Page approach. Used **standalone SPA** architecture (like HRMS) instead.

---

### Issue 2: vuedraggable Build Error

**Problem:** Build failed with `TypeError: Cannot assign to read only property 'move'`

**Cause:** `vuedraggable` library conflicts with Vite production build optimization.

**Resolution:** Removed `AdminLayout` component (which used `vuedraggable` for sidebar) and created a simplified `FrappeLayout` component.

---

### Issue 3: Asset Paths 404 Errors

**Problem:** Built assets were not loading - 404 errors for JS/CSS files.

**Cause:** Vite wasn't setting the correct base path for assets.

**Resolution:** Pass `--base=/assets/kokumi_apis/frontend/` in the build command (package.json):

```json
"build": "vite build --base=/assets/kokumi_apis/frontend/ && yarn copy-html-entry"
```

---

### Issue 4: Tailwind v4 vs v3 Incompatibility

**Problem:** Original `kokumi-website` used Tailwind v4 CSS syntax (`@import 'tailwindcss'`, `@plugin`, `@utility`), which failed with Tailwind v3 in frappe-ui-starter.

**Resolution:** Created new Tailwind v3 compatible CSS. Eventually, switched to fresh setup using Frappe UI's preset.

---

### Issue 5: ES2015 Build Target Limit

**Problem:** Build failed with `Transforming async generator functions to es2015 is not supported`

**Cause:** Axios uses async generators which aren't supported in ES2015.

**Resolution:** Changed build target to `es2018` in vite.config.js.

---

### Issue 6: PostCSS Config Module Error

**Problem:** `module is not defined in ES module scope` error during build.

**Cause:** `postcss.config.js` used CommonJS syntax (`module.exports`) but package.json had `"type": "module"`.

**Resolution:** Renamed `postcss.config.js` to `postcss.config.cjs`.

---

### Issue 7: SPA Routing - 404 on Page Refresh

**Problem:** Navigating to `/planning/test` via Vue Router works, but refreshing the page shows "404 Not Found".

**Cause:** When refreshing, the browser makes a server request for `/planning/test`, but Frappe only knows about `/planning` (the www route). It doesn't know that `/planning/test` should also serve the same SPA.

**Resolution:** Added `website_route_rules` to `hooks.py`:

```python
website_route_rules = [
    {"from_route": "/planning/<path:app_path>", "to_route": "planning"},
]
```

This tells Frappe to serve `planning.html` for all routes under `/planning/*`, allowing Vue Router to handle client-side routing even after page refreshes.

---

## Final Working Architecture (HRMS Pattern)

### Directory Structure

```
apps/kokumi_apis/
├── frontend/                          # Vue.js source
│   ├── index.html                     # Dev entry (with Jinja placeholders)
│   ├── package.json                   # Build: --base=/assets/kokumi_apis/frontend/
│   ├── vite.config.js                 # Output to ../kokumi_apis/public/frontend
│   ├── tailwind.config.js             # Uses frappe-ui preset
│   ├── postcss.config.cjs             # CommonJS format
│   └── src/
│       ├── main.js
│       ├── main.css
│       ├── App.vue
│       ├── router/index.js            # createWebHistory("/planning")
│       └── views/
│           ├── Home.vue
│           └── Test.vue
│
└── kokumi_apis/
    ├── public/frontend/               # Built assets (auto-generated)
    │   ├── index.html
    │   └── assets/
    │       ├── index-*.js
    │       ├── index-*.css
    │       └── frappe-ui-*.js
    │
    └── www/
        ├── planning.html              # Copied from public/frontend/index.html
        └── planning.py                # Python context provider
```

### Key Configuration Files

**package.json (build script):**

```json
"build": "vite build --base=/assets/kokumi_apis/frontend/ && yarn copy-html-entry",
"copy-html-entry": "cp ../kokumi_apis/public/frontend/index.html ../kokumi_apis/www/planning.html"
```

**vite.config.js:**

```javascript
build: {
    outDir: "../kokumi_apis/public/frontend",
    emptyOutDir: true,
    target: "es2015",
}
```

**router/index.js:**

```javascript
const router = createRouter({
  history: createWebHistory("/planning"), // Must match www route name
  routes,
});
```

**www/planning.py:**

```python
import frappe

no_cache = 1

def get_context(context):
    csrf_token = frappe.sessions.get_csrf_token()
    frappe.db.commit()
    context = frappe._dict()
    context.csrf_token = csrf_token
    context.boot = get_boot()
    return context

def get_boot():
    return frappe._dict({"site_name": frappe.local.site})
```

---

## Build & Deploy Commands

```bash
# Build frontend
cd apps/kokumi_apis/frontend
yarn build

# Rebuild Frappe assets
cd my-frappe-bench
source frappe-env/bin/activate
bench build --app kokumi_apis
bench --site erp.site.local clear-cache
```

---

## Access URL

- **Production:** `http://erp.site.local:8000/planning`
- **Dev Server:** `http://erp.site.local:8080` (proxies to Frappe backend)

---

## Next Steps

1. Migrate ProductionPlanning components from `kokumi-website`
2. Add dependencies: FullCalendar, ApexCharts, DaisyUI (if needed)
3. Create ProductionPlanning route and views
