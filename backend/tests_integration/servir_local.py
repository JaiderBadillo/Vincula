"""
API local con datos sintéticos para probar en el navegador (nunca usa la base ni los servicios del .env).

    python -m tests_integration.servir_local [archivo_de_sesiones.json] [vacantes]

Escribe en el archivo un token de acceso de 900 s por rol sintético, para abrir pantallas sin escribir contraseñas.
"""

import asyncio
import json
import os
import random
import sys
import uuid
from datetime import date, datetime, timedelta, timezone

from tests_integration import localdb

localdb.configure_environment()
os.environ["CORS_ORIGINS"] = '["http://localhost:4173","http://localhost:5173"]'

import uvicorn  # noqa: E402

from app.main import app  # noqa: E402
from app.core.security import create_access_token  # noqa: E402
from tests_integration import fixtures  # noqa: E402

SUBJECTS = [("Programación de Computadores", ["Python"]), ("Bases de Datos", ["PostgreSQL"]), ("Redes de Datos", []),
            ("Estadística Aplicada", []), ("Gestión de Proyectos", ["Scrum"]), ("Ingeniería de Software", ["Git"])]
SKILLS = ["Python", "PostgreSQL", "Excel", "Docker", "React", "Git"]


async def seed(vacancies: int):
    localdb.recreate()
    ids = await fixtures.seed()
    db = await fixtures.owner()
    pensum = await fixtures.insert(db, "pensums_programa", id=uuid.uuid4(), id_programa=ids["programa"], codigo_version="Pensum 2026")
    for i, (name, tools) in enumerate(SUBJECTS):
        await fixtures.insert(db, "asignaturas_pensum", id=uuid.uuid4(), id_pensum=pensum, numero_semestre=i + 1,
                              codigo_asignatura=f"A{i}", nombre=name, creditos=3, herramientas=tools)
    for letter in "abc":
        await db.execute("UPDATE egresados SET perfil_adicional = $1::jsonb WHERE id = $2",
                         json.dumps({"skills": [{"name": s, "type": "tech"} for s in random.sample(SKILLS, 3)]}), ids[f"egr_{letter}"])
    now = datetime.now(timezone.utc)
    for i in range(vacancies - 1):
        vacancy = await fixtures.insert(db, "vacantes", id=uuid.uuid4(), id_empresa=ids["empresa"], id_sede=ids["sede"],
            id_reclutador_responsable=ids["rec"], codigo_vacante=f"VAC-L-{i}", titulo=f"Desarrollador {i}", categoria="Tecnología",
            modalidad=random.choice(["Presencial", "Remoto", "Híbrido"]), tipo_contrato="Término indefinido",
            nivel_experiencia="Sin experiencia", jornada_laboral="Tiempo completo", salario_minimo=2000000,
            salario_maximo=3000000, descripcion=f"Trabajo con {', '.join(random.sample(SKILLS, 3))}.",
            responsabilidades=["Desarrollar"], requisitos=random.sample(SKILLS, 2),
            fecha_cierre=date.today() + timedelta(days=30), estado="abierta", publicado_en=now - timedelta(days=i % 60))
        await db.execute("INSERT INTO programas_afines_vacante (id_vacante, id_programa) VALUES ($1, $2)", vacancy, ids["programa"])
    await db.close()
    return ids


def main():
    output = sys.argv[1] if len(sys.argv) > 1 else None
    ids = asyncio.run(seed(int(sys.argv[2]) if len(sys.argv) > 2 else 100))
    if output:
        roles = {"egresado": ("u_egresado_a", "egr_a"), "asesor_ies": ("u_asesor_ies", "ies"),
                 "admin_ies": ("u_admin_ies", "ies"), "admin_empresa": ("u_admin_empresa", "empresa")}
        sessions = {"programa": str(ids["programa"])}
        for role, (user, entity) in roles.items():
            claims = {"sub": str(ids[user]), "rol": role, "nombre": f"Sintético {role}", "correo": f"{user}@prueba.example.com",
                      "estado_validacion": "aprobado", "id_entidad": str(ids[entity])}
            sessions[role] = {"token": create_access_token(claims), "user": {**claims, "id": claims["sub"]}}
        with open(output, "w", encoding="utf-8") as handle:
            json.dump(sessions, handle)
    uvicorn.run(app, host="127.0.0.1", port=int(os.getenv("PGTEST_API_PORT", "8000")), log_level="warning")


if __name__ == "__main__":
    main()
