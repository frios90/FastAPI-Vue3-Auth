<template>
  <div>

    <v-parallax height="400" src="https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1200" class="d-flex align-center justify-center">
      <div class="text-center text-white">
        <v-avatar size="100" class="mb-4" color="primary">
          <v-icon size="56" color="white">mdi-account-circle</v-icon>
        </v-avatar>
        <h1 class="text-h3 font-weight-bold">{{ user?.full_name || user?.username || 'Usuario' }}</h1>
        <p class="text-h6 font-weight-light">{{ user?.email || 'Sin email' }}</p>
        <v-chip color="success" dark class="mt-2">
          <v-icon start>mdi-check-circle</v-icon>
          Conectado
        </v-chip>
      </div>
    </v-parallax>

    <v-container fluid class="mt-n8">
      <v-row>
        <v-col cols="12" sm="6" md="3">
          <v-card elevation="6" class="rounded-xl" color="primary" dark>
            <v-card-text class="text-center">
              <v-icon size="40" icon="mdi-clock" class="mb-2"></v-icon>
              <div class="text-h4 font-weight-bold">10 min</div>
              <div class="text-subtitle-1">Access Token</div>
            </v-card-text>
          </v-card>
        </v-col>
        <v-col cols="12" sm="6" md="3">
          <v-card elevation="6" class="rounded-xl" color="success" dark>
            <v-card-text class="text-center">
              <v-icon size="40" icon="mdi-shield-check" class="mb-2"></v-icon>
              <div class="text-h4 font-weight-bold">8 h</div>
              <div class="text-subtitle-1">Refresh Token</div>
            </v-card-text>
          </v-card>
        </v-col>
        <v-col cols="12" sm="6" md="3">
          <v-card elevation="6" class="rounded-xl" color="info" dark>
            <v-card-text class="text-center">
              <v-icon size="40" icon="mdi-cookie" class="mb-2"></v-icon>
              <div class="text-h4 font-weight-bold">HttpOnly</div>
              <div class="text-subtitle-1">Cookie Segura</div>
            </v-card-text>
          </v-card>
        </v-col>
        <v-col cols="12" sm="6" md="3">
          <v-card elevation="6" class="rounded-xl" color="warning" dark>
            <v-card-text class="text-center">
              <v-icon size="40" icon="mdi-shield-key" class="mb-2"></v-icon>
              <div class="text-h4 font-weight-bold">JWT</div>
              <div class="text-subtitle-1">Rotación Automática</div>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>
    </v-container>

    <v-container fluid>
      <v-row>
        <v-col cols="12">
          <v-card elevation="2" class="rounded-xl">
            <v-card-title class="text-h5">
              <v-icon icon="mdi-star" color="warning" class="mr-2"></v-icon>
              Servicios Destacados
            </v-card-title>
            <v-card-text>
              <v-carousel height="300" cycle interval="5000" show-arrows="hover" hide-delimiters class="rounded-xl">
                <v-carousel-item v-for="(service, i) in featuredServices" :key="i">
                  <v-sheet height="100%" class="d-flex align-center justify-center text-center" :color="service.color" dark>
                    <div>
                      <v-icon size="64" :icon="service.icon" class="mb-4"></v-icon>
                      <h2 class="text-h4">{{ service.title }}</h2>
                      <p class="text-subtitle-1">{{ service.description }}</p>
                      <v-chip color="white" variant="tonal">{{ service.features.length }} características</v-chip>
                    </div>
                  </v-sheet>
                </v-carousel-item>
              </v-carousel>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>
    </v-container>

    <v-container fluid>
      <v-row>
        <v-col cols="12" md="8">
          <v-card elevation="2" class="rounded-xl">
            <v-card-title class="text-h5">
              <v-icon icon="mdi-chart-line" color="primary" class="mr-2"></v-icon>
              Actividad Reciente
            </v-card-title>
            <v-card-text>
              <v-responsive height="250">
                <v-sheet class="pa-4 h-100">
                  <div class="d-flex align-end justify-space-around h-100" style="gap: 12px;">
                    <div v-for="(item, i) in activityData" :key="i" class="d-flex flex-column align-center" style="flex: 1; height: 100%;">
                      <div class="rounded-lg" :style="{ height: `${item.value}%`, width: '100%', maxWidth: '40px', background: `linear-gradient(180deg, ${item.color} 0%, ${item.color}dd 100%)`, transition: 'height 0.5s ease' }"></div>
                      <span class="text-caption mt-2">{{ item.label }}</span>
                    </div>
                  </div>
                </v-sheet>
              </v-responsive>
            </v-card-text>
          </v-card>
        </v-col>

        <v-col cols="12" md="4">
          <v-card elevation="2" class="rounded-xl h-100">
            <v-card-title class="text-h5">
              <v-icon icon="mdi-account" color="primary" class="mr-2"></v-icon>
              Perfil
            </v-card-title>
            <v-divider></v-divider>
            <v-card-text class="pa-0">
              <v-list lines="two" density="compact">
                <v-list-item>
                  <template v-slot:prepend>
                    <v-avatar color="primary" variant="tonal" size="40">
                      <v-icon icon="mdi-account-circle" color="primary"></v-icon>
                    </v-avatar>
                  </template>
                  <v-list-item-title class="text-subtitle-1 font-weight-bold">{{ user?.full_name || 'Sin nombre' }}</v-list-item-title>
                  <v-list-item-subtitle>Nombre completo</v-list-item-subtitle>
                </v-list-item>
                <v-divider inset></v-divider>
                <v-list-item>
                  <template v-slot:prepend>
                    <v-avatar color="info" variant="tonal" size="40">
                      <v-icon icon="mdi-email" color="info"></v-icon>
                    </v-avatar>
                  </template>
                  <v-list-item-title class="text-subtitle-1">{{ user?.email || 'Sin email' }}</v-list-item-title>
                  <v-list-item-subtitle>Correo electrónico</v-list-item-subtitle>
                </v-list-item>
                <v-divider inset></v-divider>
                <v-list-item>
                  <template v-slot:prepend>
                    <v-avatar color="success" variant="tonal" size="40">
                      <v-icon icon="mdi-account" color="success"></v-icon>
                    </v-avatar>
                  </template>
                  <v-list-item-title class="text-subtitle-1">@{{ user?.username || 'sin usuario' }}</v-list-item-title>
                  <v-list-item-subtitle>Nombre de usuario</v-list-item-subtitle>
                </v-list-item>
                <v-divider inset></v-divider>
                <v-list-item>
                  <template v-slot:prepend>
                    <v-avatar color="warning" variant="tonal" size="40">
                      <v-icon icon="mdi-calendar" color="warning"></v-icon>
                    </v-avatar>
                  </template>
                  <v-list-item-title class="text-subtitle-1">{{ user?.created_at ? new Date(user.created_at).toLocaleDateString('es-ES', { day: 'numeric', month: 'long', year: 'numeric' }) : 'N/A' }}</v-list-item-title>
                  <v-list-item-subtitle>Miembro desde</v-list-item-subtitle>
                </v-list-item>
                <v-divider inset></v-divider>
                <v-list-item>
                  <template v-slot:prepend>
                    <v-avatar color="success" variant="tonal" size="40">
                      <v-icon icon="mdi-shield" color="success"></v-icon>
                    </v-avatar>
                  </template>
                  <v-list-item-title>
                    <v-chip color="success" size="small" class="font-weight-bold">Activo</v-chip>
                  </v-list-item-title>
                  <v-list-item-subtitle>Estado de la cuenta</v-list-item-subtitle>
                </v-list-item>
              </v-list>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>
    </v-container>

    <v-container fluid>
      <v-row>
        <v-col cols="12">
          <v-card elevation="2" class="rounded-xl">
            <v-card-title class="text-h5">
              <v-icon icon="mdi-flask" color="primary" class="mr-2"></v-icon>
              Probar Endpoints
            </v-card-title>
            <v-card-text>
              <v-btn color="primary" class="mr-2" @click="testHealth" :loading="testingHealth">
                <v-icon start>mdi-heart</v-icon>
                Health Check
              </v-btn>
              <v-btn color="info" @click="testMe" :loading="testingMe">
                <v-icon start>mdi-account</v-icon>
                GET /me
              </v-btn>
              <v-alert v-if="testResult" :type="testResult.type" class="mt-4" variant="tonal" closable @click:close="testResult = null">
                <pre class="text-wrap">{{ testResult.message }}</pre>
              </v-alert>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>
    </v-container>

    <v-parallax height="200" src="https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1200" class="d-flex align-center justify-center mt-8">
      <div class="text-center text-white">
        <h3 class="text-h5 font-weight-light">FastAPI Vue3 Auth</h3>
        <p class="text-subtitle-1 opacity-75">Autenticación segura con JWT y Refresh Token Rotation</p>
        <v-chip color="primary" dark variant="tonal">
          <v-icon start>mdi-shield-check</v-icon>
          Protegido con HTTPS
        </v-chip>
      </div>
    </v-parallax>
  </div>
</template>

<script setup>
import Navbar from '@/components/Navbar.vue'

import { computed, ref } from 'vue'
import { useAuthStore } from '@/stores/auth'
import api from '@/api/client'

const authStore = useAuthStore()
const user = computed(() => authStore.user)
const testResult = ref(null)
const testingHealth = ref(false)
const testingMe = ref(false)

const activityData = ref([
  { label: 'Lun', value: 65, color: '#4F46E5' },
  { label: 'Mar', value: 80, color: '#7C3AED' },
  { label: 'Mié', value: 45, color: '#10B981' },
  { label: 'Jue', value: 90, color: '#F59E0B' },
  { label: 'Vie', value: 70, color: '#EF4444' },
  { label: 'Sáb', value: 55, color: '#3B82F6' },
  { label: 'Dom', value: 30, color: '#8B5CF6' }
])

const featuredServices = ref([
  {
    icon: 'mdi-shield-key',
    title: 'Autenticación Segura',
    description: 'JWT con Refresh Token Rotation para máxima seguridad.',
    features: ['Access Token', 'Refresh Token', 'Cookies HttpOnly'],
    color: 'primary'
  },
  {
    icon: 'mdi-rocket',
    title: 'Rendimiento Óptimo',
    description: 'FastAPI + Vue 3 para una experiencia ultrarrápida.',
    features: ['Carga rápida', 'Optimizado', 'Escalable'],
    color: 'success'
  },
  {
    icon: 'mdi-palette',
    title: 'Diseño Moderno',
    description: 'Interfaz elegante con Vuetify 3 y temas dinámicos.',
    features: ['Responsive', 'Dark/Light', 'Animaciones'],
    color: 'warning'
  }
])

const testHealth = async () => {
  testingHealth.value = true
  try {
    const response = await api.get('/health')
    testResult.value = {
      type: 'success',
      message: JSON.stringify(response.data, null, 2)
    }
  } catch (error) {
    testResult.value = {
      type: 'error',
      message: error.message
    }
  } finally {
    testingHealth.value = false
  }
}

const testMe = async () => {
  testingMe.value = true
  try {
    const response = await api.get('/auth/me')
    testResult.value = {
      type: 'success',
      message: JSON.stringify(response.data, null, 2)
    }
  } catch (error) {
    testResult.value = {
      type: 'error',
      message: error.message
    }
  } finally {
    testingMe.value = false
  }
}
</script>

<style scoped>
.v-card {
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.v-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 25px rgba(0,0,0,0.1) !important;
}
.v-carousel-item .v-sheet {
  background: linear-gradient(135deg, var(--v-theme-primary) 0%, var(--v-theme-secondary) 100%);
}
.opacity-75 {
  opacity: 0.75;
}
</style>
