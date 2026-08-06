import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', name: 'login', component: () => import('@/pages/AuthPage.vue') },
    { path: '/dashboard', name: 'dashboard', component: () => import('@/pages/DashboardPage.vue') },
    { path: '/workflows', name: 'workflows', component: () => import('@/pages/WorkflowsPage.vue') },
    { path: '/runs', name: 'runs', component: () => import('@/pages/RunsPage.vue') },
  ],
})

export default router
