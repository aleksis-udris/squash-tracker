import { createRouter, createWebHistory } from "vue-router";

const routes = [
  {
    path: "/",
    name: "home",
    component: () => import("../views/HomeView.vue"),
  },
  {
    path: "/rankings",
    name: "rankings",
    component: () => import("../views/RankingsView.vue"),
  },
  {
    path: "/sweden",
    name: "sweden",
    component: () => import("../views/SwedenView.vue"),
  },
  {
    path: "/live",
    name: "live",
    component: () => import("../views/LiveView.vue"),
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior() {
    return { top: 0 };
  },
});

export default router;
