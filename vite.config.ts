import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'

// https://vite.dev/config/
export default defineConfig({
  ...(process.env.POCKETPT_ALPHA_PROXY === '1' ? {cacheDir: '.private-alpha/vite-cache'} : {}),
  plugins: [react(), tailwindcss()],
  server: {
    proxy: {
      ...(process.env.POCKETPT_ALPHA_PROXY === '1' ? {
        '/api/private-alpha': {target: 'http://127.0.0.1:5009', changeOrigin: false},
      } : {}),
      "/api":{ 
        target: "http://127.0.0.1:5000",
      changeOrigin: true,
      }
    }
  }
});
