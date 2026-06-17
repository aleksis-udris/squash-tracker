import { defineConfig } from "vite";
import vue from "@vitejs/plugin-vue";

// https://vite.dev/config/
export default defineConfig({
  plugins: [vue()],
  server: {
    port: 5173,
    // In dev, proxy /api straight to the FastAPI backend so the app works
    // with VITE_API_BASE_URL left empty and without needing CORS at all.
    // Override the target with BACKEND_URL if your backend runs elsewhere.
    proxy: {
      "/api": {
        target: process.env.BACKEND_URL || "http://localhost:8000",
        changeOrigin: true,
      },
    },
  },
});
