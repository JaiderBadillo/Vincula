# Pruebas 2 de Víncula

El informe principal de esta ronda está en la carpeta superior, en PDF y Word. Las tablas de contraste también se encuentran allí. Las rutas que comienzan con `trazas/`, `capturas/` y `logs/` en las tablas se abren dentro de esta carpeta de ejecución.

## Entorno y referencia

La línea base es `Pruebas/ejecuciones/20261130-214936-04aeeaf` y la revisión complementaria es `20261201-065452-f49dac8-revision`. Las suites de la primera ronda usaron a6ef320 con cambios de trabajo, y la prueba complementaria de arranques usó f49dac8. Se verificaron las huellas de los 151 archivos incluidos en el manifiesto original. La repetición se hizo en el proyecto local con 3e5abfa y los cambios presentes. El inventario SHA-256 incluye los archivos fuente, incluso módulos y pruebas locales aún sin commit.

La carpeta scripts conserva los instrumentos de cada etapa. Para repetir, crear una carpeta hermana vacía, copiar scripts y arranque_frio.py, y crear los subdirectorios logs, trazas, capturas, referencia_ia, evaluacion_humana y muestras_excel. Usar las dependencias de ambiente.json. Ejecutar desde la nueva carpeta. Para los informes, seleccionar otra carpeta de salida en contraste.py si se quiere conservar esta comparación.

```powershell
python -B scripts/inventario.py
python -B scripts/requisitos.py
python -B scripts/suites.py backend
python -B scripts/suites.py integracion
python -B scripts/suites.py frontend
python -B scripts/flujos_negocio.py
python -B scripts/correo_local.py
node scripts/puntaje.mjs
python -B scripts/pilotos.py
python -B scripts/planes_piloto.py
python -B scripts/documentos_reproducibles.py
python -B scripts/ui_local.py
python -B scripts/flujo_roles.py
python -B scripts/flujo_roles.py --faq
python -B arranque_frio.py
python -B scripts/rendimiento.py
python -B scripts/evaluar_referencias.py
python -B scripts/cierre_matriz.py
python -B scripts/series_y_fichas.py
python -B scripts/fidelidad_ocr.py
python -B scripts/contraste.py
python -B scripts/informe_r2.py
```

Los 20 CV, los documentos de pénsum, los datos del ranking y las planillas se encuentran en referencia_ia y evaluacion_humana. Los libros Excel creados por las pruebas están en muestras_excel. Los conteos de suites son subconjuntos de la matriz completa. Los controles suplementarios del tablero y la ortografía del OCR se publican aparte para conservar el denominador comparable. Los percentiles corresponden al rango más próximo. Para consultar mínimos, máximos, muestras fallidas y percentiles por ronda, abrir Comparacion_tiempos.csv en la carpeta Pruebas 2.

## Destinos y medición

Los ensayos HTTP activos utilizaron la aplicación en loopback, PostgreSQL temporal y datos sintéticos. El buzón local sustituyó el transporte de correo. Se probaron clasificación local, extracción y recuperación de fragmentos. Las llamadas a proveedores de IA se sustituyeron cuando correspondía. En producción solo se consultaron las métricas y metadatos de Render en modo de lectura. trazas/render.json conserva región, despliegues, intervalos y respuesta del proveedor. Una serie vacía indica ausencia de observaciones disponibles en esa consulta.

## Verificación

logs/etapas.txt documenta el momento de cada etapa automática. logs/compilacion.txt conserva la salida del build aislado y su código de salida. Las aserciones de interfaz y las capturas están en trazas y capturas. Las planillas de referencia humana se dejan para los dos autores. La tabla de 104 cláusulas reproduce el juicio histórico con su fecha implícita en la ronda, cruza los casos equivalentes y mantiene pendiente el juicio integral de esta segunda ronda.
