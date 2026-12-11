
import { createRouter, createWebHistory } from 'vue-router'

import DashboardView from '../views/DashboardView.vue'
import PredictionView from '../views/PredictionView.vue'
import AboutModelView from '../views/AboutModelView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'dashboard',
      component: DashboardView
    },
    {
      path: '/prediction',
      name: 'prediction',
      component: PredictionView
    },
    {
      path: '/about-model',
      name: 'about-model',
      component: AboutModelView
    }
  ],
})

export default router
