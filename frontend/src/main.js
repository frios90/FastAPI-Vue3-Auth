import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import router from './router'
import vuetify from './plugins/vuetify'
import './style.css'

const app = createApp(App)

app.use(createPinia())
app.use(router)
app.use(vuetify)

// Inicializar sesión después de montar
app.mount('#app')

// Intentar restaurar sesión
import { useAuthStore } from '@/stores/auth'
const authStore = useAuthStore()
authStore.refreshSession()
