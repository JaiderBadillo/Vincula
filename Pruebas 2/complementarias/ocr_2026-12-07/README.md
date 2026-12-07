# Verificación complementaria del OCR (7 de diciembre de 2026)

La imagen de `referencia_ia/documentos/pensum_ocr.pdf` (Pruebas 2) se generó con una tipografía sin vocales
acentuadas y con los nombres recortados a 22 caracteres. Por eso la cifra de 10 de 24 nombres exactos de
`fidelidad_ocr.csv` no mide la fidelidad del OCR. Los archivos históricos se conservan sin cambios.

Aquí se repite la comparación con una imagen en Arial (24 px) y nombres completos. Sin red ni base de datos.

Resultado, igual con el código evaluado (3e5abfa) y con el posterior: 24 de 24 nombres exactos,
34 habilidades y 43 herramientas, tanto en el PDF con texto como en el escaneado.

Límite: es una imagen digital limpia (sin inclinación, ruido ni sombras), no un documento escaneado real.

Para reproducir, desde la raíz del repositorio y con las dependencias del backend instaladas (Windows):

    mkdir v3e5
    git archive 3e5abfa backend/app | tar -x -C v3e5
    cp "Pruebas 2/complementarias/ocr_2026-12-07/retest.py" .
    python retest.py v3e5 3e5abfa
