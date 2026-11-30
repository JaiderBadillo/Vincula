"""
Mide en LOCAL, con datos sintéticos, los tiempos de catálogo, filtros, consulta vectorial y endpoint completo.

    python -m tests_integration.medir_latencias [vacantes] [concurrencia] [muestras]

HTTP real (uvicorn, un proceso, como en Render) y PostgreSQL local. Los vectores (768) son sintéticos y ya
están guardados: la inferencia del proveedor de embeddings queda EXCLUIDA y bloqueada.
"""

import asyncio
import json
import platform
import random
import re
import statistics
import sys
import threading
import time
import uuid
from datetime import date, datetime, timedelta, timezone

from tests_integration import localdb

localdb.configure_environment()

import httpx  # noqa: E402
import uvicorn  # noqa: E402

from app.main import app  # noqa: E402  (antes que los submódulos: hay un ciclo de importación previo)

from app.core.config import settings  # noqa: E402
from app.modules.ai_engine import embeddings  # noqa: E402
from tests_integration import fixtures  # noqa: E402

PORT = 8765
WORDS = "python sql excel logística contable ventas redes soporte análisis datos gestión java calidad".split()


async def random_vectors(texts):
    return [[random.gauss(0, 1) for _ in range(settings.EMBEDDINGS_DIM)] for _ in texts]


async def blocked(texts):
    raise AssertionError("la medición no debe llamar al proveedor")


async def prepare(count):
    localdb.recreate()
    ids = await fixtures.seed()
    db = await fixtures.owner()
    now = datetime.now(timezone.utc)
    rows = [(uuid.uuid4(), ids["empresa"], ids["sede"], ids["rec"], f"VAC-M-{i}",
             f"{random.choice(WORDS).title()} {i}", "Operaciones", random.choice(["Presencial", "Remoto", "Híbrido"]),
             "Término indefinido", "Sin experiencia", "Tiempo completo", " ".join(random.choices(WORDS, k=40)),
             ["Apoyar"], random.sample(WORDS, 3), 1500000 + (i % 20) * 200000, 2000000 + (i % 20) * 200000,
             date.today() + timedelta(days=30), "abierta", now - timedelta(minutes=i)) for i in range(count - 1)]
    await db.executemany("""INSERT INTO vacantes (id, id_empresa, id_sede, id_reclutador_responsable, codigo_vacante,
        titulo, categoria, modalidad, tipo_contrato, nivel_experiencia, jornada_laboral, descripcion, responsabilidades,
        requisitos, salario_minimo, salario_maximo, fecha_cierre, estado, publicado_en)
        VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11,$12,$13,$14,$15,$16,$17,$18,$19)""", rows)
    await db.close()
    return ids


async def measure(client, url, params, samples, concurrency, headers):
    times, errors, vector_ms = [], 0, []
    gate = asyncio.Semaphore(concurrency)

    async def one():
        nonlocal errors
        async with gate:
            started = time.perf_counter()
            try:
                res = await client.get(url, params=params, headers=headers)
                res.raise_for_status()
            except Exception as exc:
                errors += 1
                print(f"error en {url}: {type(exc).__name__} {str(exc)[:200]}", file=sys.stderr)
                return
            times.append((time.perf_counter() - started) * 1000)
            found = re.search(r"vectorial;dur=([\d.]+)", res.headers.get("server-timing", ""))
            if found:
                vector_ms.append(float(found.group(1)))

    await asyncio.gather(*(one() for _ in range(samples)))
    return times, errors, vector_ms


def p(values, q):
    return round(statistics.quantiles(values, n=100, method="inclusive")[q - 1], 1) if len(values) > 1 else None


async def main(count, concurrency, samples):
    settings.EMBEDDINGS_ENABLED, settings.GEMINI_API_KEY = True, "no-se-usa"
    embeddings.embed = random_vectors
    ids = await prepare(count)

    server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=PORT, log_level="critical"))
    # Calentamiento: genera y guarda los vectores sintéticos con el mismo texto que usa la aplicación.
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    while not server.started:
        await asyncio.sleep(0.05)
    async with httpx.AsyncClient(base_url=f"http://127.0.0.1:{PORT}", timeout=60) as client:
        login = await client.post("/api/v1/auth/login",
                                  json={"correo": "u_egresado_a@prueba.example.com", "password": fixtures.PASSWORD})
        login.raise_for_status()
        auth = {"authorization": f"Bearer {login.json()['access_token']}"}
        (await client.get("/api/v1/ia/vacantes-recomendadas", params={"limit": 50}, headers=auth)).raise_for_status()
        embeddings.embed = blocked

        scenarios = [
            ("Catálogo paginado (50)", "/api/v1/vacantes", {"limit": 50}, samples),
            ("Filtro modalidad", "/api/v1/vacantes", {"limit": 50, "modalidad": "Remoto"}, samples),
            ("Filtro salario", "/api/v1/vacantes", {"limit": 50, "salario_min": 2700000, "salario_max": 3500000}, samples),
            ("Búsqueda por texto", "/api/v1/vacantes", {"limit": 50, "q": "python"}, samples),
            ("Afinidad de una oferta", f"/api/v1/ia/matching/evaluar/{ids['vacante']}", {}, samples),
            ("Recomendaciones (todo el catálogo)", "/api/v1/ia/vacantes-recomendadas", {"limit": 50}, max(20, samples // 4)),
            ("Recomendaciones filtradas", "/api/v1/ia/vacantes-recomendadas", {"limit": 50, "modalidad": "Remoto", "q": "python"}, max(20, samples // 4)),
        ]
        results = []
        for name, url, params, n in scenarios:
            for level in (1, concurrency):
                times, errors, vector = await measure(client, url, params, n, level, auth)
                results.append({"operacion": name, "concurrencia": level, "muestras": n, "errores": errors,
                                "p50_ms": p(times, 50), "p95_ms": p(times, 95), "max_ms": round(max(times), 1) if times else None,
                                "vectorial_p95_ms": p(vector, 95)})
                print(json.dumps(results[-1], ensure_ascii=False), flush=True)
    server.should_exit = True
    thread.join(timeout=10)
    print(json.dumps({"entorno": f"{platform.system()} {platform.release()}, Python {platform.python_version()}, "
                                 f"{platform.processor()}", "vacantes": count, "dimension": settings.EMBEDDINGS_DIM}))


if __name__ == "__main__":
    arguments = [int(a) for a in sys.argv[1:]] + [500, 10, 100][len(sys.argv) - 1:]
    asyncio.run(main(*arguments[:3]))
