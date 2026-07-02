<template>
  <v-app-bar elevation="2" color="surface">
    <v-container fluid class="d-flex align-center">
      <!-- Mostrar contenido solo si NO está en login o register -->
      <template v-if="!isAuthPage">
        <RouterLink to="/dashboard" class="text-decoration-none">
          <div class="d-flex align-center">
            <v-icon size="32" class="mr-2" color="primary">mdi-rocket-launch</v-icon>
            <span class="text-h6 font-weight-bold">FastAPI Vue3 Auth</span>
          </div>
        </RouterLink>

        <v-spacer />

        <v-btn variant="text" prepend-icon="mdi-view-dashboard" to="/dashboard">Inicio</v-btn>
        <v-btn variant="text" prepend-icon="mdi-information" to="/about">Sobre Nosotros</v-btn>
        <v-btn variant="text" prepend-icon="mdi-tools" to="/services">Servicios</v-btn>

        <v-divider vertical class="mx-4" />

        <v-btn variant="text" @click="toggleTheme" :prepend-icon="currentTheme === 'light' ? 'mdi-weather-sunny' : 'mdi-weather-night'" class="mr-2">
          {{ currentTheme === 'light' ? 'Claro' : 'Oscuro' }}
        </v-btn>

        <v-divider vertical class="mx-4" />

        <div class="d-flex align-center">
          <v-chip color="primary" variant="tonal" class="mr-3">
            {{ user?.full_name || user?.username || 'Usuario' }}
          </v-chip>
          <v-btn color="error" prepend-icon="mdi-logout" @click="handleLogout" :loading="loading">
            Cerrar Sesión
          </v-btn>
        </div>
      </template>

      <!-- Mostrar mensaje de ingreso si está en login o register -->
      <template v-else>
        <div class="d-flex align-center w-100 justify-space-between">
          <div class="d-flex align-center">
            <v-icon size="32" class="mr-2" color="primary">mdi-rocket-launch</v-icon>
            <span class="text-h6 font-weight-bold">FastAPI Vue3 Auth</span>
          </div>
          <div class="d-flex align-center">
            <v-chip color="primary" variant="tonal" class="mr-3">
              <v-icon start size="18">mdi-login</v-icon>
              Ingresa para continuar
            </v-chip>
            <v-btn variant="text" @click="toggleTheme" :prepend-icon="currentTheme === 'light' ? 'mdi-weather-sunny' : 'mdi-weather-night'">
              {{ currentTheme === 'light' ? 'Claro' : 'Oscuro' }}
            </v-btn>
          </div>
        </div>
      </template>
    </v-container>
  </v-app-bar>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { useThemeToggle } from '@/composables/useTheme'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()
const { currentTheme, toggleTheme } = useThemeToggle()
const loading = ref(false)

const user = computed(() => authStore.user)

// Detectar si está en login o register
const isAuthPage = computed(() => {
  return route.name === 'Login' || route.name === 'Register'
})

const handleLogout = async () => {
  loading.value = true
  await authStore.logout()
  loading.value = false
  router.push('/login')
}
</script>

<style scoped>
.text-decoration-none {
  text-decoration: none;
}
.w-100 {
  width: 100%;
}
.justify-space-between {
  justify-content: space-between;
}
</style>
