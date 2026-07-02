import { ref, watch } from 'vue'
import { useTheme } from 'vuetify'

const themeState = ref(localStorage.getItem('theme') || 'light')

export function useThemeToggle() {
  const vuetifyTheme = useTheme()

  vuetifyTheme.global.name.value = themeState.value

  const toggleTheme = () => {
    const newTheme = themeState.value === 'light' ? 'dark' : 'light'
    themeState.value = newTheme
    vuetifyTheme.global.name.value = newTheme
    localStorage.setItem('theme', newTheme)
  }

  const initTheme = () => {
    vuetifyTheme.global.name.value = themeState.value
  }

  return {
    currentTheme: themeState,
    toggleTheme,
    initTheme,
  }
}
