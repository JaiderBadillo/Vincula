"""
Calibra la conversión de coseno a porcentaje con pares FICTICIOS afines y ajenos (proveedor real, sin base).

    python -m tests_integration.calibrar_afinidad

Es una calibración preliminar de 8 oficios; debe repetirse con perfiles revisados por personas.
"""

import asyncio
import os

os.environ["DATABASE_URL"] = "postgresql+asyncpg://nadie@127.0.0.1:1/ninguna"

from app.main import app  # noqa: E402,F401
from app.modules.ai_engine import embeddings  # noqa: E402

PAIRS = [
    ("Ingeniera de sistemas. Python, SQL, APIs REST. Proyecto de aplicación web.", "Desarrollador backend junior. Python, servicios web y bases de datos."),
    ("Contador público. Causación, impuestos, conciliaciones bancarias, Siigo.", "Auxiliar contable. Registro de facturas, conciliaciones y declaraciones."),
    ("Ingeniero industrial. Inventarios, rutas de despacho, tiempos y movimientos.", "Analista de logística. Control de inventario y programación de despachos."),
    ("Técnica en mercadeo. Redes sociales, campañas y atención al cliente.", "Asistente de marketing digital. Contenidos y pauta en redes sociales."),
    ("Profesional en salud ocupacional. Matriz de riesgos y capacitaciones SST.", "Coordinador SST. Sistema de gestión de seguridad y salud en el trabajo."),
    ("Tecnólogo en electrónica. Instrumentación, PLC y mantenimiento.", "Técnico de automatización. Programación de PLC y mantenimiento de sensores."),
    ("Administradora de empresas. Nómina, selección y contratación.", "Auxiliar de talento humano. Procesos de selección y liquidación de nómina."),
    ("Diseñador de modas. Patronaje, confección y fichas técnicas.", "Diseñador de colección textil. Bocetos, patronaje y fichas de producto."),
]


async def main():
    vectors = await embeddings.embed([p for p, _ in PAIRS] + [v for _, v in PAIRS])
    profiles, vacancies = vectors[:len(PAIRS)], vectors[len(PAIRS):]
    related, other = [], []
    for i, profile in enumerate(profiles):
        for j, vacancy in enumerate(vacancies):
            (related if i == j else other).append(embeddings.cosine(profile, vacancy))
    for name, values in (("afines", related), ("ajenos", other)):
        values.sort()
        print(f"{name}: n={len(values)} min={values[0]:.3f} mediana={values[len(values) // 2]:.3f} max={values[-1]:.3f}")


if __name__ == "__main__":
    asyncio.run(main())
