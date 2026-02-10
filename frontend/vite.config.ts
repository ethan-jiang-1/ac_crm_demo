import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import path from 'path'

// Read backend port from environment or use default
const BACKEND_PORT = process.env.BACKEND_PORT || '8000'

export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'),
    },
  },
  test: {
    exclude: ['e2e/**'],
    alias: {
      '@': path.resolve(__dirname, './src'),
    },
  },
  server: {
    port: 3000,
    strictPort: false, // Allow auto-increment if 3000 is taken
    proxy: {
      '/api': {
        target: `http://localhost:${BACKEND_PORT}`,
        changeOrigin: true,
      },
    },
  },
  preview: {
    port: 3000,
    strictPort: false,
  },
})
