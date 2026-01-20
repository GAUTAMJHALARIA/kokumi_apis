import frappeUIPreset from "frappe-ui/src/tailwind/preset"

export default {
    presets: [frappeUIPreset],
    content: [
        "./index.html",
        "./src/**/*.{vue,js,ts,jsx,tsx}",
        "./node_modules/frappe-ui/src/components/**/*.{vue,js,ts,jsx,tsx}",
        "../node_modules/frappe-ui/src/components/**/*.{vue,js,ts,jsx,tsx}",
    ],
    theme: {
        extend: {
            fontFamily: {
                outfit: ['Outfit', 'sans-serif'],
            },
        },
    },
    plugins: [require("daisyui")],
    daisyui: {
        themes: ["light", "dark", "acid"],
    },
}
