"""
Supresión y disociación de los datos del titular (RF-035, RNF-013, Ley 1581 de 2012).

Regla: nunca se borran registros de la empresa, de la IES ni de terceros. La fila de `usuarios` se conserva
sin datos identificables para que las claves foráneas y la trazabilidad sigan siendo válidas.
"""

import json
import logging
import re
from datetime import datetime, timezone
from urllib.parse import unquote

from sqlalchemy import text

from app.core.config import settings
from app.integrations.supabase_storage import SupabaseStorageService

logger = logging.getLogger(__name__)

CV_BUCKET = "vincula-hojas-de-vida"
ANON_DOMAIN = "suprimido.example.com"  # dominio reservado: no recibe correo y supera la validación de formato
ANON_NAME = "Cuenta suprimida"
JUSTIFICATION = (
    "Supresión solicitada por el titular. Se conservan disociados los registros de procesos de selección de "
    "empresas y terceros, la auditoría de seguridad y la constancia de este trámite; los documentos jurídicos "
    "de empresas e instituciones pertenecen a la entidad y no se eliminan con la cuenta de una persona."
)
_STORAGE_URL = re.compile(r"/storage/v1/object/(?:public/|sign/|authenticated/)?([^/]+)/([^?]+)")


def storage_object(url):
    """(bucket, ruta) de una URL de Supabase Storage; None para data URI o enlaces externos."""
    match = _STORAGE_URL.search(url or "")
    return (match.group(1), unquote(match.group(2))) if match else None


async def _run(db, sql, **params):
    return await db.execute(text(sql), params)


async def open_request(db, user, kind, decision, justification, detail=None):
    done = datetime.now(timezone.utc) if decision == "rechazada" else None
    return (await _run(db, """INSERT INTO solicitudes_titular
        (id_usuario, rol, tipo, autenticacion, decision, justificacion, cerrado_en, detalle)
        VALUES (:u, :r, :t, :a, :d, :j, :c, CAST(:x AS jsonb)) RETURNING id""",
        u=user.id, r=str(user.rol), t=kind, a="sesion+contrasena" if kind == "supresion" else "sesion",
        d=decision, j=justification, c=done, x=json.dumps(detail or {}, ensure_ascii=False))).scalar_one()


async def close_request(db, request_id, detail, complete):
    await _run(db, """UPDATE solicitudes_titular SET ejecutado_en = COALESCE(ejecutado_en, now()),
        cerrado_en = CASE WHEN :ok THEN now() ELSE NULL END, detalle = detalle || CAST(:x AS jsonb) WHERE id = :i""",
        ok=complete, x=json.dumps(detail, ensure_ascii=False), i=request_id)


async def _suppress_graduate(db, user, summary, files, prefixes):
    graduate = (await _run(db, """SELECT id, nombre_completo, url_avatar, url_portada
                                  FROM egresados WHERE id_usuario = :u""", u=user.id)).first()
    if not graduate:
        return
    urls = [graduate.url_avatar, graduate.url_portada]
    urls += (await _run(db, "SELECT url_archivo FROM archivos_hoja_vida WHERE id_egresado = :e", e=graduate.id)).scalars().all()
    urls += (await _run(db, "SELECT url_diploma_pdf FROM academicos_egresado WHERE id_egresado = :e", e=graduate.id)).scalars().all()
    files.update(filter(None, map(storage_object, urls)))
    prefixes.update({(CV_BUCKET, f"hojas-de-vida/{graduate.id}"),
                     (settings.SUPABASE_STORAGE_BUCKET_DIPLOMAS, f"diplomas/{graduate.id}")})
    summary["postulaciones_propias_suprimidas"] = (await _run(db, """UPDATE vacantes v
        SET total_postulantes = GREATEST(v.total_postulantes - 1, 0)
        FROM postulaciones p WHERE p.id_vacante = v.id AND p.id_egresado = :e""", e=graduate.id)).rowcount
    if len((graduate.nombre_completo or "").split()) > 1:  # nombre completo en avisos enviados a terceros
        await _run(db, """UPDATE notificaciones SET titulo = replace(titulo, :n, 'un egresado'),
            mensaje = replace(mensaje, :n, 'un egresado')
            WHERE strpos(mensaje, :n) > 0 OR strpos(titulo, :n) > 0""", n=graduate.nombre_completo)
    await _run(db, "DELETE FROM vectores_ia WHERE tipo = 'egresado' AND id_entidad = :e", e=graduate.id)
    await _run(db, "DELETE FROM egresados WHERE id = :e", e=graduate.id)  # cascada: perfil, HV, postulaciones
    summary["perfil_egresado"] = "suprimido"


async def _suppress_company_member(db, user, summary, files, anon_email):
    member = (await _run(db, "SELECT id, id_empresa, url_avatar FROM reclutadores_empresa WHERE id_usuario = :u",
                         u=user.id)).first()
    if not member:
        return
    files.update(filter(None, [storage_object(member.url_avatar)]))
    heir = (await _run(db, """SELECT r.id, u.rol::text AS rol FROM reclutadores_empresa r
        JOIN usuarios u ON u.id = r.id_usuario
        WHERE r.id_empresa = :c AND r.id <> :r AND u.estado = 'activo'
        ORDER BY (u.rol::text = 'admin_empresa') DESC, r.creado_en LIMIT 1""", c=member.id_empresa, r=member.id)).first()
    if heir:
        summary["vacantes_reasignadas"] = (await _run(db, """UPDATE vacantes SET id_reclutador_responsable = :h
            WHERE id_reclutador_responsable = :r""", h=heir.id, r=member.id)).rowcount
    else:
        summary["vacantes_disociadas"] = (await _run(db, """SELECT count(*) FROM vacantes
            WHERE id_reclutador_responsable = :r""", r=member.id)).scalar_one()
    if str(user.rol) == "admin_empresa" and (not heir or heir.rol != "admin_empresa"):
        summary["pendiente_operativo"] = "La empresa queda sin administrador activo: asignar relevo."
    await _run(db, "DELETE FROM favoritos_banco_talento WHERE id_reclutador = :r", r=member.id)
    await _run(db, "DELETE FROM asignacion_reclutadores_sedes WHERE id_reclutador = :r", r=member.id)
    await _run(db, """UPDATE reclutadores_empresa SET nombre_completo = :n, correo_corporativo = :m,
        telefono = NULL, cargo = :n, url_avatar = NULL, estado = 'inactive', ultimo_acceso_en = NULL WHERE id = :r""",
        n=ANON_NAME, m=anon_email, r=member.id)


async def _suppress_advisor(db, user, summary, anon_email):
    advisor = (await _run(db, "SELECT id, id_institucion FROM asesores_ies WHERE id_usuario = :u", u=user.id)).first()
    if not advisor:
        return
    if str(user.rol) == "admin_ies":
        others = (await _run(db, """SELECT count(*) FROM asesores_ies a JOIN usuarios u ON u.id = a.id_usuario
            WHERE a.id_institucion = :i AND a.id <> :a AND u.estado = 'activo' AND u.rol::text = 'admin_ies'""",
            i=advisor.id_institucion, a=advisor.id)).scalar_one()
        if not others:
            summary["pendiente_operativo"] = "La institución queda sin administrador activo: asignar relevo."
    await _run(db, "DELETE FROM asignacion_asesores_programas WHERE id_asesor = :a", a=advisor.id)
    await _run(db, """UPDATE asesores_ies SET nombre_completo = :n, correo_institucional = :m, telefono = NULL,
        cargo = :n, estado = 'inactivo' WHERE id = :a""", n=ANON_NAME, m=anon_email, a=advisor.id)


async def suppress_account(db, user):
    """Ejecuta la disociación dentro de la transacción en curso. Devuelve (resumen, archivos, prefijos)."""
    summary, files, prefixes = {}, set(), set()
    anon_email = f"suprimido-{user.id.hex}@{ANON_DOMAIN}"
    role = str(user.rol)
    if role == "egresado":
        await _suppress_graduate(db, user, summary, files, prefixes)
    elif role in ("admin_empresa", "reclutador_empresa"):
        await _suppress_company_member(db, user, summary, files, anon_email)
    elif role in ("admin_ies", "asesor_ies"):
        await _suppress_advisor(db, user, summary, anon_email)

    for table in ("notificaciones", "codigos_recuperacion", "accesos_asesor_ies", "sesiones_refresco"):
        await _run(db, f"DELETE FROM {table} WHERE id_usuario = :u", u=user.id)
    await _run(db, "UPDATE reportes_vacante SET detalle = NULL WHERE id_reportante = :u", u=user.id)

    user.correo_electronico = anon_email
    user.contrasena_hash = "!suprimida"  # no es un hash bcrypt: ninguna contraseña coincide
    user.google_sub = None
    user.ultimo_acceso_en = None
    user.estado = "inactivo"
    summary["cuenta"] = "disociada"
    return summary, files, prefixes


async def delete_files(files, prefixes):
    """Borra de Storage después del commit. Devuelve (borrados, pendientes) para la constancia."""
    pending = []
    objects = set(files)
    for bucket, prefix in prefixes:
        names = await SupabaseStorageService.list_documents(bucket, prefix)
        if names is None:
            pending.append(f"{bucket}/{prefix}/*")
        else:
            objects.update((bucket, name) for name in names)
    deleted = 0
    for bucket, path in sorted(objects):
        if await SupabaseStorageService.delete_document(bucket, path):
            deleted += 1
        else:
            pending.append(f"{bucket}/{path}")
    return deleted, pending
