import { createRouter, createWebHistory } from "vue-router"

const routes = [
    {
        path: "/",
        name: "Home",
        component: () => import("@/views/Home.vue"),
    },
    {
        path: "/test",
        name: "Test",
        component: () => import("@/views/Test.vue"),
    },
    {
        path: "/advance-planning",
        name: "AdvancePlanning",
        component: () => import("@/views/AdvancePlanning/AdvancePlanning.vue"),
        meta: {
            title: "Advance Planning",
        },
    },
]

const router = createRouter({
    history: createWebHistory("/planning"),
    routes,
})

// Update document title based on route meta
router.beforeEach((to, from, next) => {
    document.title = to.meta.title ? `Kokumi - ${to.meta.title}` : "Kokumi Planning"
    next()
})

export default router

