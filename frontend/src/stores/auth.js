import { defineStore } from 'pinia'
import api from '@/api/client'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    accessToken: null,
    user: null,
    loading: false,
    _authCheckDone: false,
  }),

  getters: {
    isAuthenticated: (state) => !!state.accessToken && !!state.user,
    getUser: (state) => state.user,
  },

  actions: {
    setAccessToken(token) {
      this.accessToken = token
    },

    setUser(user) {
      this.user = user
    },

    clearSession() {
      this.accessToken = null
      this.user = null
      this._authCheckDone = false
    },

    forceReady() {
      this._authCheckDone = true
    },

    async checkSession() {
      try {
        const response = await api.get('/auth/check')
        return response.data.has_session
      } catch {
        return false
      }
    },

    async login(credentials) {
      this.loading = true
      try {
        const response = await api.post('/auth/login', credentials)
        this.setAccessToken(response.data.access_token)
        await this.fetchCurrentUser()
        this._authCheckDone = true
        return { success: true }
      } catch (error) {
        const message = error.response?.data?.detail || 'Error de autenticación'
        return { success: false, error: message }
      } finally {
        this.loading = false
      }
    },

    async register(userData) {
      this.loading = true
      try {
        await api.post('/auth/register', userData)
        return { success: true }
      } catch (error) {
        const message = error.response?.data?.detail || 'Error en el registro'
        return { success: false, error: message }
      } finally {
        this.loading = false
      }
    },

    async fetchCurrentUser() {
      if (!this.accessToken) {
        return null
      }
      
      try {
        const response = await api.get('/auth/me')
        this.setUser(response.data)
        return response.data
      } catch (error) {
        if (error.response?.status === 401) {
          this.clearSession()
        }
        throw error
      }
    },

    async refreshSession() {
      try {
        const response = await api.post('/auth/refresh')
        const newAccessToken = response.data.access_token
        this.setAccessToken(newAccessToken)
        await this.fetchCurrentUser()
        this._authCheckDone = true
        return true
      } catch (error) {
        this.clearSession()
        this._authCheckDone = true
        return false
      }
    },

    async logout() {
      try {
        await api.post('/auth/logout')
      } catch (error) {
        console.error('Error en logout:', error)
      }
      this.clearSession()
      this._authCheckDone = true
    }
  }
})
