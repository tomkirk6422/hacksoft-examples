import { createRouter, createWebHistory } from "vue-router";
import Home from "./pages/Home.vue";
import CreateBook from "./pages/CreateBook.vue";

const routes = [
  { path: "/", component: Home },
  { path: "/create-book", component: CreateBook },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
