import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vite.dev/config/
export default defineConfig(({ command }) => ({
  plugins: [react()],
  // Root in dev. For builds, BASE_PATH is set by CI to where the site is
  // published (e.g. /NMRLitmus/pr-preview/pr-3/); the default is the main site.
  base: command === 'serve' ? '/' : (process.env.BASE_PATH ?? '/NMRLitmus/'),
  build: {
    rollupOptions: {
      output: {
        manualChunks: {
          'plotly': ['plotly.js-dist-min', 'react-plotly.js'],
          'vendor': ['react', 'react-dom'],
          'numerical': ['ml-levenberg-marquardt']
        }
      }
    }
  }
}))
