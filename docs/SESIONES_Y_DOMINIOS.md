# Cookie de sesión con Vercel y Render

`vercel.app` y `onrender.com` son sitios distintos, así que el navegador **no envía** una cookie `SameSite=Strict` de la API si la web la llama directamente a Render.

**Configuración compatible (preparada, sin verificar en producción):**

1. `vercel.json` reenvía `/api/v1/*` a `https://vincula-api.onrender.com/api/v1/*`, de modo que web y API comparten origen.
2. En Vercel: `VITE_API_BASE_URL=/api/v1` y volver a desplegar.
3. Alternativa: dominio propio con `app.` y `api.` del mismo sitio.

No usar `REFRESH_COOKIE_SAMESITE=none` sin añadir antes protección CSRF: dejaría de cumplir RNF-004.

**Verificar en una vista previa:** que el inicio de sesión crea la cookie `vincula_rt`; que a los 15 minutos la sesión se renueva; que al salir ya no renueva; que la auditoría registra la IP del cliente (`X-Forwarded-For`, que el cliente puede falsear si llega directo a Render); que las cargas de archivos y las consultas de hasta 45 s pasan por el reenvío.
