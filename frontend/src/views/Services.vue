<template>
  <div>

    <v-main>
      <v-container>
        <v-row>
          <v-col cols="12">
            <v-card class="pa-6" elevation="2">
              <v-card-title class="text-h4 text-center">Nuestros Servicios</v-card-title>
              <v-card-subtitle class="text-center">Descubre lo que ofrecemos</v-card-subtitle>
            </v-card>
          </v-col>
        </v-row>

        <v-row>
          <v-col cols="12" md="4" v-for="service in services" :key="service.id">
            <v-card class="pa-4" elevation="2" height="100%">
              <v-card-title class="text-center">
                <v-icon size="48" :icon="service.icon"></v-icon>
                <div class="text-h6 mt-2">{{ service.title }}</div>
              </v-card-title>
              <v-card-text>
                {{ service.description }}
                <v-divider class="my-3"></v-divider>
                <v-chip
                  v-for="feature in service.features"
                  :key="feature"
                  color="primary"
                  variant="tonal"
                  size="small"
                  class="mr-1 mb-1"
                >
                  {{ feature }}
                </v-chip>
              </v-card-text>
            </v-card>
          </v-col>
        </v-row>
      </v-container>
    </v-main>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const services = ref([
  {
    id: 1,
    icon: 'mdi-shield-key',
    title: 'Autenticación Segura',
    description: 'Sistema de autenticación robusto con JWT y Refresh Token Rotation para máxima seguridad.',
    features: ['Access Token (10 min)', 'Refresh Token (8 horas)', 'Cookies HttpOnly', 'Protección CSRF']
  },
  {
    id: 2,
    icon: 'mdi-account',
    title: 'Gestión de Usuarios',
    description: 'Administración completa de usuarios con registro, login, y perfiles personalizados.',
    features: ['Registro de usuarios', 'Login seguro', 'Perfiles personalizados', 'Gestión de sesiones']
  },
  {
    id: 3,
    icon: 'mdi-shield-check',
    title: 'Seguridad Avanzada',
    description: 'Protección contra ataques comunes con prácticas de seguridad de nivel empresarial.',
    features: ['CORS configurado', 'Protección XSS', 'Rotación de tokens', 'Logout seguro']
  },
  {
    id: 4,
    icon: 'mdi-api',
    title: 'API RESTful',
    description: 'API completa y documentada con todos los endpoints necesarios para tu aplicación.',
    features: ['Documentación Swagger', 'Endpoints protegidos', 'Refresh automático', 'Respuestas JSON']
  },
  {
    id: 5,
    icon: 'mdi-palette',
    title: 'Interfaz Moderna',
    description: 'UI elegante y responsiva construida con Vue 3 y Vuetify 3.',
    features: ['Diseño responsive', 'Componentes modernos', 'Animaciones suaves', 'Experiencia fluida']
  },
  {
    id: 6,
    icon: 'mdi-rocket',
    title: 'Rendimiento Optimizado',
    description: 'Aplicación rápida y eficiente con las mejores prácticas de desarrollo.',
    features: ['Carga rápida', 'Código optimizado', 'Escalable', 'Mantenible']
  }
])
</script>
