import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import App from './App.vue'
import ConsultaCND from './components/ConsultaCND.vue'
import HistoryPage from './components/History.vue'

const routes = [
  { path: '/', component: ConsultaCND },
  { path: '/history', component: HistoryPage }
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

createApp(App).use(router).mount('#app')
