<template>
  <v-app>
    <v-main>
      <Navbar />
      <router-view />
    </v-main>
  </v-app>
</template>

<script setup>
import { onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import Navbar from '@/components/Navbar.vue'

const authStore = useAuthStore()

onMounted(async () => {
  // Verificar si hay sesión activa (cookie)
  const hasSession = await authStore.checkSession()
  
  if (hasSession) {
    // Solo si hay cookie, intentar restaurar sesión
    await authStore.refreshSession()
  } else {
    // Si no hay cookie, marcar como listo sin hacer nada
    authStore.forceReady()
  }
})
</script>
