<template>
  <div>
    <v-container fluid>
      <v-row>
        <v-col cols="12">
          <v-card class="pa-6" elevation="2" rounded="xl">
            <v-card-title class="text-h3 text-center font-weight-bold">
              <v-icon icon="mdi-information" color="primary" size="40" class="mr-3"></v-icon>
              Documentación Técnica
            </v-card-title>
            <v-card-subtitle class="text-h6 text-center text-medium-emphasis">
              FastAPI + Vue 3 + JWT + Refresh Token Rotation
            </v-card-subtitle>
            <v-divider class="my-4"></v-divider>
            <v-card-text>
              <p class="text-body-1 text-center">
                Esta plataforma es una <strong>base sólida</strong> para proyectos que requieren autenticación segura con JWT.
                Proporciona una implementación completa de <strong>Access Token</strong> y <strong>Refresh Token</strong>
                con rotación automática, siguiendo las mejores prácticas de seguridad.
              </p>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>

      <v-row>
        <v-col cols="12" md="6">
          <v-card class="pa-4" elevation="2" rounded="xl" height="100%">
            <v-card-title class="text-h5">
              <v-icon icon="mdi-stack-overflow" color="primary" class="mr-2"></v-icon>
              Tecnologías Utilizadas
            </v-card-title>
            <v-divider class="my-2"></v-divider>
            <v-card-text>
              <v-list density="compact" lines="two">
                <v-list-item v-for="tech in technologies" :key="tech.name">
                  <template v-slot:prepend>
                    <v-avatar color="primary" variant="tonal" size="36">
                      <v-icon :icon="tech.icon" color="primary"></v-icon>
                    </v-avatar>
                  </template>
                  <v-list-item-title class="font-weight-bold">{{ tech.name }}</v-list-item-title>
                  <v-list-item-subtitle>{{ tech.description }}</v-list-item-subtitle>
                </v-list-item>
              </v-list>
            </v-card-text>
          </v-card>
        </v-col>

        <v-col cols="12" md="6">
          <v-card class="pa-4" elevation="2" rounded="xl" height="100%">
            <v-card-title class="text-h5">
              <v-icon icon="mdi-database" color="success" class="mr-2"></v-icon>
              Modelo de Base de Datos
            </v-card-title>
            <v-divider class="my-2"></v-divider>
            <v-card-text>
              <v-expansion-panels variant="accordion">
                <v-expansion-panel title="users" value="users">
                  <v-expansion-panel-text>
                    <v-table density="compact">
                      <thead>
                        <tr><th>Campo</th><th>Tipo</th><th>Descripción</th></tr>
                      </thead>
                      <tbody>
                        <tr v-for="col in usersColumns" :key="col.name">
                          <td><code>{{ col.name }}</code></td>
                          <td>{{ col.type }}</td>
                          <td>{{ col.description }}</td>
                        </tr>
                      </tbody>
                    </v-table>
                  </v-expansion-panel-text>
                </v-expansion-panel>
                <v-expansion-panel title="refresh_tokens" value="refresh_tokens">
                  <v-expansion-panel-text>
                    <v-table density="compact">
                      <thead>
                        <tr><th>Campo</th><th>Tipo</th><th>Descripción</th></tr>
                      </thead>
                      <tbody>
                        <tr v-for="col in refreshColumns" :key="col.name">
                          <td><code>{{ col.name }}</code></td>
                          <td>{{ col.type }}</td>
                          <td>{{ col.description }}</td>
                        </tr>
                      </tbody>
                    </v-table>
                  </v-expansion-panel-text>
                </v-expansion-panel>
              </v-expansion-panels>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>

      <v-row>
        <v-col cols="12" md="4">
          <v-card class="pa-4" elevation="2" rounded="xl" height="100%" color="primary" dark>
            <v-card-title class="text-h5">
              <v-icon icon="mdi-shield-key" class="mr-2"></v-icon>
              Autenticación
            </v-card-title>
            <v-divider class="my-2" color="white" opacity="0.3"></v-divider>
            <v-card-text>
              <v-list density="compact" dark>
                <v-list-item v-for="item in authDetails" :key="item.label">
                  <v-list-item-title>
                    <v-chip size="small" color="white" variant="tonal" class="mr-2">{{ item.label }}</v-chip>
                    {{ item.value }}
                  </v-list-item-title>
                </v-list-item>
              </v-list>
            </v-card-text>
          </v-card>
        </v-col>

        <v-col cols="12" md="4">
          <v-card class="pa-4" elevation="2" rounded="xl" height="100%" color="success" dark>
            <v-card-title class="text-h5">
              <v-icon icon="mdi-flask" class="mr-2"></v-icon>
              Endpoints API
            </v-card-title>
            <v-divider class="my-2" color="white" opacity="0.3"></v-divider>
            <v-card-text>
              <v-list density="compact" dark>
                <v-list-item v-for="endpoint in apiEndpoints" :key="endpoint.path">
                  <v-list-item-title>
                    <v-chip size="small" :color="endpoint.method === 'POST' ? 'warning' : 'info'" variant="tonal" class="mr-2">{{ endpoint.method }}</v-chip>
                    <code class="text-white">{{ endpoint.path }}</code>
                  </v-list-item-title>
                  <v-list-item-subtitle class="text-white opacity-75">{{ endpoint.description }}</v-list-item-subtitle>
                </v-list-item>
              </v-list>
            </v-card-text>
          </v-card>
        </v-col>

        <v-col cols="12" md="4">
          <v-card class="pa-4" elevation="2" rounded="xl" height="100%" color="info" dark>
            <v-card-title class="text-h5">
              <v-icon icon="mdi-code-braces" class="mr-2"></v-icon>
              Variables de Entorno
            </v-card-title>
            <v-divider class="my-2" color="white" opacity="0.3"></v-divider>
            <v-card-text>
              <v-list density="compact" dark>
                <v-list-item v-for="env in envVars" :key="env.name">
                  <v-list-item-title>
                    <code class="text-white">{{ env.name }}</code>
                  </v-list-item-title>
                  <v-list-item-subtitle class="text-white opacity-75">{{ env.description }}</v-list-item-subtitle>
                </v-list-item>
              </v-list>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>

      <v-row>
        <v-col cols="12">
          <v-card class="pa-4" elevation="2" rounded="xl">
            <v-card-title class="text-h5">
              <v-icon icon="mdi-rocket-launch" color="primary" class="mr-2"></v-icon>
              Cómo Levantar el Proyecto
            </v-card-title>
            <v-divider class="my-2"></v-divider>
            <v-card-text>
              <v-stepper v-model="step" class="elevation-0" style="background: transparent;">
                <v-stepper-header>
                  <v-stepper-item v-for="(item, i) in steps" :key="i" :value="i + 1" :title="item.title"></v-stepper-item>
                </v-stepper-header>

                <v-stepper-window v-model="step">
                  <v-stepper-window-item v-for="(item, i) in steps" :key="i" :value="i + 1">
                    <v-card flat>
                      <v-card-text>
                        <div v-for="(cmd, idx) in item.commands" :key="idx" class="mb-2">
                          <v-chip size="small" color="primary" variant="tonal" class="mr-2">$</v-chip>
                          <code class="text-body-1">{{ cmd }}</code>
                        </div>
                        <v-alert v-if="item.note" type="info" variant="tonal" class="mt-3">
                          {{ item.note }}
                        </v-alert>
                      </v-card-text>
                    </v-card>
                  </v-stepper-window-item>
                </v-stepper-window>
              </v-stepper>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>

      <v-row>
        <v-col cols="12">
          <v-card class="pa-4" elevation="2" rounded="xl">
            <v-card-title class="text-h5">
              <v-icon icon="mdi-shield-check" color="success" class="mr-2"></v-icon>
              Flujo de Autenticación
            </v-card-title>
            <v-divider class="my-2"></v-divider>
            <v-card-text>
              <v-timeline side="end" density="comfortable">
                <v-timeline-item v-for="item in authFlow" :key="item.id" :dot-color="item.color" size="small">
                  <v-card class="elevation-0">
                    <v-card-text>
                      <div class="d-flex align-center">
                        <v-icon :icon="item.icon" :color="item.color" class="mr-3"></v-icon>
                        <div>
                          <div class="font-weight-bold">{{ item.title }}</div>
                          <div class="text-caption text-medium-emphasis">{{ item.description }}</div>
                        </div>
                      </div>
                    </v-card-text>
                  </v-card>
                </v-timeline-item>
              </v-timeline>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>

      <v-row>
        <v-col cols="12">
          <v-card class="pa-4" elevation="2" rounded="xl" color="success" dark>
            <v-card-text class="text-center">
              <v-icon icon="mdi-check-circle" size="48" class="mb-2"></v-icon>
              <h3 class="text-h5 font-weight-light">¿Listo para comenzar?</h3>
              <p class="text-subtitle-1 opacity-75">Esta base está lista para ser extendida con tus propias funcionalidades.</p>
              <v-btn color="white" variant="tonal" class="mt-2" to="/dashboard">
                <v-icon start>mdi-rocket</v-icon>
                Ir al Dashboard
              </v-btn>
            </v-card-text>
          </v-card>
        </v-col>
      </v-row>
    </v-container>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import Navbar from '@/components/Navbar.vue'

const step = ref(1)

const technologies = [
  { name: 'FastAPI', icon: 'mdi-server', description: 'Framework Python moderno para APIs RESTful' },
  { name: 'Vue 3', icon: 'mdi-vuejs', description: 'Framework progresivo para interfaces de usuario' },
  { name: 'Vuetify 3', icon: 'mdi-palette', description: 'Framework UI basado en Material Design' },
  { name: 'PostgreSQL', icon: 'mdi-database', description: 'Base de datos relacional robusta' },
  { name: 'JWT', icon: 'mdi-shield-key', description: 'JSON Web Tokens para autenticación' },
  { name: 'Pinia', icon: 'mdi-database-cog', description: 'Store de estado para Vue 3' }
]

const usersColumns = [
  { name: 'id', type: 'BIGSERIAL', description: 'Identificador único del usuario' },
  { name: 'email', type: 'VARCHAR(255)', description: 'Correo electrónico (único)' },
  { name: 'username', type: 'VARCHAR(100)', description: 'Nombre de usuario (único)' },
  { name: 'hashed_password', type: 'VARCHAR(255)', description: 'Contraseña hasheada con bcrypt' },
  { name: 'full_name', type: 'VARCHAR(255)', description: 'Nombre completo del usuario' },
  { name: 'is_active', type: 'BOOLEAN', description: 'Indica si la cuenta está activa' },
  { name: 'is_superuser', type: 'BOOLEAN', description: 'Indica si es administrador' },
  { name: 'created_at', type: 'TIMESTAMP', description: 'Fecha de creación de la cuenta' }
]

const refreshColumns = [
  { name: 'id', type: 'BIGSERIAL', description: 'Identificador único del token' },
  { name: 'user_id', type: 'BIGINT', description: 'ID del usuario (FK)' },
  { name: 'token_hash', type: 'TEXT', description: 'Hash del refresh token' },
  { name: 'expires_at', type: 'TIMESTAMP', description: 'Fecha de expiración' },
  { name: 'revoked', type: 'BOOLEAN', description: 'Indica si fue revocado' },
  { name: 'created_at', type: 'TIMESTAMP', description: 'Fecha de creación' },
  { name: 'device_info', type: 'TEXT', description: 'Información del dispositivo' },
  { name: 'ip_address', type: 'INET', description: 'Dirección IP del usuario' }
]

const authDetails = [
  { label: 'Access Token', value: '10 minutos de duración' },
  { label: 'Refresh Token', value: '8 horas de duración' },
  { label: 'Cookie', value: 'HttpOnly, SameSite=Lax' },
  { label: 'Rotación', value: 'Automática en cada refresh' },
  { label: 'Logout', value: 'Revoca el refresh token' },
  { label: 'Algoritmo', value: 'HS256' }
]

const apiEndpoints = [
  { method: 'POST', path: '/auth/register', description: 'Registro de nuevos usuarios' },
  { method: 'POST', path: '/auth/login', description: 'Inicio de sesión' },
  { method: 'POST', path: '/auth/refresh', description: 'Renovación de Access Token' },
  { method: 'POST', path: '/auth/logout', description: 'Cierre de sesión' },
  { method: 'GET', path: '/auth/me', description: 'Información del usuario autenticado' },
  { method: 'GET', path: '/health', description: 'Verificar estado del servidor' }
]

const envVars = [
  { name: 'DATABASE_URL', description: 'URL de conexión a PostgreSQL' },
  { name: 'SECRET_KEY', description: 'Clave secreta para JWT' },
  { name: 'ALGORITHM', description: 'Algoritmo de encriptación (HS256)' },
  { name: 'ACCESS_TOKEN_EXPIRE_MINUTES', description: 'Duración del Access Token' },
  { name: 'REFRESH_TOKEN_EXPIRE_HOURS', description: 'Duración del Refresh Token' },
  { name: 'CORS_ORIGINS', description: 'Orígenes permitidos para CORS' }
]

const steps = [
  {
    title: 'Clonar y Entorno',
    commands: ['git clone https://github.com/frios90/FastAPI-Vue3-Auth.git', 'cd fastapi-vue3-auth/backend', 'python -m venv venv', 'source venv/bin/activate'],
    note: 'Asegúrate de tener Python 3.10+ y PostgreSQL instalados.'
  },
  {
    title: 'Backend',
    commands: ['pip install -r requirements.txt', 'cp .env.example .env', '# Configurar DATABASE_URL en .env', 'python init_db.py', 'uvicorn app.main:app --reload --port 8100'],
    note: 'El backend correrá en http://localhost:8100'
  },
  {
    title: 'Frontend',
    commands: ['cd ../frontend', 'npm install', 'cp .env.example .env', '# Configurar VITE_API_URL=http://localhost:8100', 'npm run dev'],
    note: 'El frontend correrá en http://localhost:5173'
  },
  {
    title: 'Probar',
    commands: ['# Registrar usuario', 'curl -X POST http://localhost:8100/auth/register -H "Content-Type: application/json" -d \'{"email":"test@test.com","username":"test","password":"Test123!","full_name":"Test"}\'', '# Login', 'curl -X POST http://localhost:8100/auth/login -H "Content-Type: application/json" -d \'{"email":"test@test.com","password":"Test123!"}\''],
    note: '¡Listo! La aplicación está funcionando.'
  }
]

const authFlow = [
  { id: 1, color: 'primary', icon: 'mdi-login', title: 'Login', description: 'Usuario envía credenciales al backend' },
  { id: 2, color: 'success', icon: 'mdi-shield-key', title: 'Generación de Tokens', description: 'Se crean Access Token (10 min) y Refresh Token (8 h)' },
  { id: 3, color: 'info', icon: 'mdi-cookie', title: 'Cookie HttpOnly', description: 'Refresh Token se almacena en cookie segura' },
  { id: 4, color: 'warning', icon: 'mdi-sync', title: 'Refresh Automático', description: 'Cuando expira Access Token, se renueva automáticamente' },
  { id: 5, color: 'error', icon: 'mdi-logout', title: 'Logout', description: 'Se revoca el Refresh Token en la base de datos' }
]
</script>

<style scoped>
.v-card {
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.v-card:hover {
  transform: translateY(-2px);
}
code {
  background: rgba(0,0,0,0.05);
  padding: 2px 6px;
  border-radius: 4px;
  font-size: 0.85rem;
}
.v-stepper {
  box-shadow: none !important;
}
.v-timeline-item .v-card {
  background: transparent !important;
}
.opacity-75 {
  opacity: 0.75;
}
</style>
