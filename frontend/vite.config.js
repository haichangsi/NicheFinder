// frontend/vite.config.js
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    // Setting host to true forces Vite to listen on 0.0.0.0,
    // making the server accessible from the host machine outside the Docker network.
    host: true, 
    port: 5173,
    // The watch configuration manages Hot Module Replacement behavior
    watch: {
      // usePolling circumvents file-system event propagation issues in Docker
      usePolling: true,
      interval: 300 
    }
  }
})