import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'

// https://vite.dev/config/
export default defineConfig({
  // Keep optimised dependencies under node_modules so React/Babel does not
  // transform Vite's already-bundled React runtime a second time.
  ...(process.env.POCKETPT_ALPHA_PROXY === '1' ? {cacheDir: '.private-alpha/node_modules/.vite'} : {}),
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
