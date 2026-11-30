"""Datos sintéticos mínimos: una empresa, dos IES, usuarios de cada rol, una vacante y dos candidatos."""

import uuid
from datetime import date, timedelta

import asyncpg

from app.core.security import get_password_hash
from tests_integration import localdb

PASSWORD = "Sintetica-123*"


async def owner():
    return await asyncpg.connect(localdb.OWNER_URL.replace("+asyncpg", ""))


async def insert(db, table, **values):
    columns = ", ".join(values)
    marks = ", ".join(f"${i + 1}" for i in range(len(values)))
    await db.execute(f"INSERT INTO {table} ({columns}) VALUES ({marks})", *values.values())
    return values.get("id")


async def user(db, role, tag):
    return await insert(db, "usuarios", id=uuid.uuid4(), correo_electronico=f"{tag}@prueba.example.com",
                        contrasena_hash=get_password_hash(PASSWORD), rol=role)


async def seed() -> dict:
    db = await owner()
    ids = {}
    try:
        ids["empresa"] = await insert(db, "empresas", id=uuid.uuid4(), razon_social="Empresa Sintética SAS",
            nombre_comercial="Sintética", nit="900000001-1", codigo_ciiu="6201", descripcion_ciiu="Software",
            sector_economico="Tecnología", tamano_empresa="Pequeña", departamento="Santander", ciudad="Bucaramanga",
            direccion="Calle 1", telefono="6000000", correo_contacto="contacto@prueba.example.com",
            nombre_representante_legal="Representante Sintético", documento_representante_legal="1",
            persona_contacto="Contacto", estado="aprobado")
        ids["sede"] = await insert(db, "sedes_empresa", id=uuid.uuid4(), id_empresa=ids["empresa"],
            nombre="Principal", departamento="Santander", ciudad="Bucaramanga", direccion="Calle 1",
            telefono="6000000", correo="sede@prueba.example.com")
        for key, role in (("u_admin_empresa", "admin_empresa"), ("u_reclutador", "reclutador_empresa"),
                          ("u_egresado_a", "egresado"), ("u_egresado_b", "egresado"), ("u_egresado_c", "egresado"),
                          ("u_admin_ies", "admin_ies"), ("u_asesor_ies", "asesor_ies"), ("u_otro_ies", "asesor_ies"),
                          ("u_super", "superadmin_vincula")):
            ids[key] = await user(db, role, key)
        for key, u in (("rec_admin", "u_admin_empresa"), ("rec", "u_reclutador")):
            ids[key] = await insert(db, "reclutadores_empresa", id=uuid.uuid4(), id_usuario=ids[u],
                id_empresa=ids["empresa"], nombre_completo=f"Persona {key}", correo_corporativo=f"{key}@prueba.example.com",
                cargo="Selección", estado="active")
        for key, nit, snies in (("ies", "800000001-1", "9901"), ("ies2", "800000002-2", "9902")):
            ids[key] = await insert(db, "instituciones", id=uuid.uuid4(), nombre_oficial=f"IES Sintética {snies}",
                nombre_corto=f"IES{snies}", codigo_snies=snies, nit=nit, caracter_academico="Universidad",
                nombre_rector="Rectoría", documento_rector="1", persona_contacto="Contacto", direccion="Calle 2",
                ciudad="Bucaramanga", departamento="Santander", telefono="6000001",
                correo_institucional=f"{key}@prueba.example.com", estado="aprobado")
        for key, u, ies in (("adm_ies", "u_admin_ies", "ies"), ("asesor", "u_asesor_ies", "ies"), ("otro", "u_otro_ies", "ies2")):
            ids[key] = await insert(db, "asesores_ies", id=uuid.uuid4(), id_usuario=ids[u], id_institucion=ids[ies],
                nombre_completo=f"Persona {key}", correo_institucional=f"{key}@prueba.example.com", cargo="Coordinación")
        ids["sede_ies"] = await insert(db, "sedes_institucion", id=uuid.uuid4(), id_institucion=ids["ies"],
            nombre="Central", departamento="Santander", ciudad="Bucaramanga", direccion="Calle 2")
        ids["facultad"] = await insert(db, "facultades", id=uuid.uuid4(), id_institucion=ids["ies"], codigo="ING",
            nombre="Ingenierías")
        ids["programa"] = await insert(db, "programas_academicos", id=uuid.uuid4(), id_institucion=ids["ies"],
            id_facultad=ids["facultad"], id_sede=ids["sede_ies"], codigo_interno="SIS", codigo_snies="99010", nombre="Ingeniería de Sistemas",
            nivel_formacion="Profesional Universitario", modalidad="Presencial", duracion_semestres=10, total_creditos=160)
        ids["vacante"] = await insert(db, "vacantes", id=uuid.uuid4(), id_empresa=ids["empresa"], id_sede=ids["sede"],
            id_reclutador_responsable=ids["rec"], codigo_vacante="VAC-IT-1", titulo="Desarrollador Python",
            categoria="Tecnología", modalidad="Remoto", tipo_contrato="Término indefinido",
            nivel_experiencia="Sin experiencia", jornada_laboral="Tiempo completo", salario_minimo=2500000,
            salario_maximo=3000000, descripcion="Servicios web con Python y SQL.", responsabilidades=["Desarrollar"], requisitos=["Python"],
            fecha_cierre=date.today() + timedelta(days=30), estado="abierta", total_postulantes=2)
        for letter in "abc":
            egr = ids[f"egr_{letter}"] = await insert(db, "egresados", id=uuid.uuid4(), id_usuario=ids[f"u_egresado_{letter}"],
                numero_documento=f"100{letter}", tipo_documento="CC", nombre_completo=f"Egresado Sintético {letter.upper()}",
                ciudad_residencia="Bucaramanga", telefono=f"300000000{ord(letter) % 10}",
                correo_personal=f"personal_{letter}@prueba.example.com", biografia=f"Biografía {letter}")
            await insert(db, "academicos_egresado", id=uuid.uuid4(), id_egresado=egr, id_institucion=ids["ies"],
                id_programa=ids["programa"], nivel_formacion="Profesional Universitario", ano_graduacion=2025,
                url_diploma_pdf=f"https://x.supabase.co/storage/v1/object/public/vincula-diplomas-validados/diplomas/{egr}/d.pdf")
            ids[f"cv_{letter}"] = await insert(db, "archivos_hoja_vida", id=uuid.uuid4(), id_egresado=egr,
                nombre_archivo="hv.pdf", tamano_kb=10, es_predeterminado=True,
                url_archivo=f"https://x.supabase.co/storage/v1/object/public/vincula-hojas-de-vida/hojas-de-vida/{egr}/h.pdf")
        for letter in "ab":
            post = ids[f"post_{letter}"] = await insert(db, "postulaciones", id=uuid.uuid4(), id_vacante=ids["vacante"],
                id_egresado=ids[f"egr_{letter}"], id_hoja_vida=ids[f"cv_{letter}"])
            await insert(db, "historial_fases_postulacion", id=uuid.uuid4(), id_postulacion=post,
                         fase_nueva="en_revision", cambiado_por_usuario=ids["u_reclutador"])
            await insert(db, "notas_reclutador_postulacion", id=uuid.uuid4(), id_postulacion=post,
                         id_reclutador=ids["rec"], texto_nota="Nota sintética")
        await insert(db, "bitacora_actividad_empresa", id=uuid.uuid4(), id_empresa=ids["empresa"],
                     id_usuario=ids["u_reclutador"], tipo_evento="creacion_vacante", entidad_afectada="vacante",
                     id_registro_afectado=ids["vacante"], descripcion="Vacante creada")
        await insert(db, "notificaciones", id=uuid.uuid4(), id_usuario=ids["u_reclutador"], tipo="postulacion",
                     titulo="Nueva postulación", mensaje="Egresado Sintético A se postuló")
        await insert(db, "notificaciones", id=uuid.uuid4(), id_usuario=ids["u_admin_empresa"], tipo="postulacion",
                     titulo="Nueva postulación", mensaje="Egresado Sintético A se postuló")
    finally:
        await db.close()
    return ids
