import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import tailwindcss from '@tailwindcss/vite';

// En Vercel la API se llama por la misma web (reenvío en vercel.json): así la cookie SameSite=Strict viaja.
// Se fija aquí para que no dependa de la variable guardada en el panel.
if (process.env.VERCEL) process.env.VITE_API_BASE_URL = '/api/v1';

export default defineConfig({
  plugins: [react(), tailwindcss()],
});
