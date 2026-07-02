<template>
  <v-app>
    <v-main class="d-flex align-center justify-center" style="min-height: 100vh;">
      <v-container fluid class="fill-height">
        <v-row align="center" justify="center">
          <v-col cols="12" sm="8" md="6" lg="4">
            <v-card class="elevation-12 rounded-xl">
              <v-card-item class="text-center pt-6">
                <v-icon icon="mdi-account-plus" size="56" color="success" class="mb-2"></v-icon>
                <h2 class="text-h4 font-weight-bold">Crear Cuenta</h2>
                <p class="text-subtitle-1 text-medium-emphasis mt-1">Regístrate para comenzar</p>
              </v-card-item>

              <v-card-text>
                <v-form @submit.prevent="handleRegister" ref="form">
                  <v-text-field
                    v-model="form.full_name"
                    label="Nombre completo"
                    prepend-inner-icon="mdi-account"
                    placeholder="Juan Pérez"
                    variant="outlined"
                    :rules="[v => !!v || 'El nombre es requerido']"
                    required
                  ></v-text-field>

                  <v-text-field
                    v-model="form.username"
                    label="Nombre de usuario"
                    prepend-inner-icon="mdi-account-circle"
                    placeholder="juanperez"
                    variant="outlined"
                    :rules="[v => !!v || 'El usuario es requerido']"
                    required
                  ></v-text-field>

                  <v-text-field
                    v-model="form.email"
                    label="Email"
                    type="email"
                    prepend-inner-icon="mdi-email"
                    placeholder="tu@email.com"
                    variant="outlined"
                    :rules="[
                      v => !!v || 'El email es requerido',
                      v => /.+@.+\..+/.test(v) || 'Email inválido'
                    ]"
                    required
                  ></v-text-field>

                  <v-text-field
                    v-model="form.password"
                    label="Contraseña"
                    :type="showPassword ? 'text' : 'password'"
                    prepend-inner-icon="mdi-lock"
                    :append-inner-icon="showPassword ? 'mdi-eye-off' : 'mdi-eye'"
                    @click:append-inner="showPassword = !showPassword"
                    variant="outlined"
                    :rules="[
                      v => !!v || 'La contraseña es requerida',
                      v => v.length >= 6 || 'Mínimo 6 caracteres'
                    ]"
                    required
                  ></v-text-field>

                  <v-text-field
                    v-model="form.confirmPassword"
                    label="Confirmar contraseña"
                    :type="showPassword ? 'text' : 'password'"
                    prepend-inner-icon="mdi-lock-check"
                    variant="outlined"
                    :rules="[
                      v => !!v || 'Confirma tu contraseña',
                      v => v === form.password || 'Las contraseñas no coinciden'
                    ]"
                    required
                  ></v-text-field>

                  <v-alert v-if="error" type="error" variant="tonal" class="mt-4" closable @click:close="error = ''">
                    {{ error }}
                  </v-alert>

                  <v-alert v-if="success" type="success" variant="tonal" class="mt-4" closable @click:close="success = ''">
                    {{ success }}
                  </v-alert>

                  <v-btn
                    type="submit"
                    color="success"
                    size="large"
                    block
                    class="mt-6"
                    :loading="loading"
                    :disabled="loading"
                    rounded="lg"
                  >
                    {{ loading ? 'Registrando...' : 'Registrarse' }}
                  </v-btn>
                </v-form>
              </v-card-text>

              <v-card-actions class="justify-center pb-6">
                <span class="text-medium-emphasis">¿Ya tienes cuenta?</span>
                <v-btn variant="text" color="primary" :to="{ name: 'Login' }" class="font-weight-bold">
                  Inicia sesión
                </v-btn>
              </v-card-actions>
            </v-card>
          </v-col>
        </v-row>
      </v-container>
    </v-main>
  </v-app>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const form = ref({
  full_name: '',
  username: '',
  email: '',
  password: '',
  confirmPassword: ''
})

const showPassword = ref(false)
const loading = ref(false)
const error = ref('')
const success = ref('')
const formRef = ref(null)

const handleRegister = async () => {
  error.value = ''
  success.value = ''

  const { valid } = await formRef.value.validate()
  if (!valid) return

  loading.value = true

  const result = await authStore.register({
    full_name: form.value.full_name,
    username: form.value.username,
    email: form.value.email,
    password: form.value.password
  })

  loading.value = false

  if (result.success) {
    success.value = 'Registro exitoso! Ahora puedes iniciar sesión.'
    setTimeout(() => {
      router.push('/login')
    }, 2000)
  } else {
    error.value = result.error
  }
}
</script>
