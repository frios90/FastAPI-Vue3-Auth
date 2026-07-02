import { createVuetify } from 'vuetify'
import * as components from 'vuetify/components'
import * as directives from 'vuetify/directives'
import { aliases, mdi } from 'vuetify/iconsets/mdi'
import '@mdi/font/css/materialdesignicons.css'
import 'vuetify/styles'

export default createVuetify({
  components,
  directives,
  icons: {
    defaultSet: 'mdi',
    aliases,
    sets: {
      mdi,
    },
  },
  theme: {
    defaultTheme: 'light',
    themes: {
      light: {
        dark: false,
        colors: {
          primary: '#0F172A',
          secondary: '#1E293B',
          accent: '#3B82F6',
          success: '#10B981',
          error: '#EF4444',
          warning: '#F59E0B',
          info: '#6366F1',
          background: '#F8FAFC',
          surface: '#FFFFFF',
          'on-background': '#0F172A',
          'on-surface': '#0F172A',
        },
      },
      dark: {
        dark: true,
        colors: {
          primary: '#F8FAFC',
          secondary: '#94A3B8',
          accent: '#3B82F6',
          success: '#34D399',
          error: '#F87171',
          warning: '#FBBF24',
          info: '#818CF8',
          background: '#0F172A',
          surface: '#1E293B',
          'on-background': '#F8FAFC',
          'on-surface': '#F8FAFC',
        },
      },
    },
  },
})
