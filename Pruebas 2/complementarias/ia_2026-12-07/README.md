# Ejemplos con el proveedor real (7 de diciembre de 2026)

Se ejecutaron después de la campaña, con el código evaluado (3e5abfa), perfiles, vacantes, guías y hojas de vida
sintéticos y sin base de datos. No sustituyen la evaluación pendiente (CP-MATCH-010 y CP-RAG-026).

- `afinidad_semantica.csv`: 100 parejas, con y sin el cargo de interés como titular del perfil.
- `afinidad_textos.json` y `vectores.json`: textos enviados y vectores de `gemini-embedding-001`.
- `copiloto_respuestas.json`: ocho respuestas completas con sus fragmentos, citas, tiempos y avisos.
  Se llamó a `generate_reply` y `cite` sin el perfil académico ni las vacantes que el sistema toma de la base de datos.

Observado y sin revisión factual completa: `guia-2` cita una guía junto a cifras que la guía no contiene, y el
cierre de `entrevista-1` apoya el método STAR en una guía que no lo menciona.

Para reproducir (usa la clave de Gemini del archivo `.env` indicado; consume cuota y las respuestas pueden variar),
desde la raíz del repositorio:

    mkdir v3e5
    git archive 3e5abfa backend/app | tar -x -C v3e5
    python "Pruebas 2/complementarias/ia_2026-12-07/generar.py" v3e5 "Pruebas 2/ejecuciones/R2_3e5abfa/referencia_ia" backend/.env salida
