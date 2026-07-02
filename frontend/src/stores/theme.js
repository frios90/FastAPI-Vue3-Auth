import { defineStore } from 'pinia'
import { useTheme } from 'vuetify'

export const useThemeStore = defineStore('theme', {
  state: () => ({
    currentTheme: localStorage.getItem('theme') || 'light',
  }),
  
  actions: {
    toggleTheme() {
      const vuetifyTheme = useTheme()
      const newTheme = this.currentTheme === 'light' ? 'dark' : 'light'
      this.currentTheme = newTheme
      vuetifyTheme.global.name.value = newTheme
      localStorage.setItem('theme', newTheme)
    },
    
    initTheme() {
      const vuetifyTheme = useTheme()
      vuetifyTheme.global.name.value = this.currentTheme
    }
  }
})
