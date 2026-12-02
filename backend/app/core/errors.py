"""
Errores con motivo concreto para el usuario, en un solo lugar.

Sin estos manejadores, un dato repetido o un fallo no previsto respondía un 500 en texto plano y la
web solo podía decir «no se pudo». Ahora cada choque con la base dice qué dato chocó, y todo error
inesperado responde JSON con un código de referencia que también queda en el registro del servidor.
"""

import logging
import re
import uuid

from fastapi import Request
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError

logger = logging.getLogger("vincula.errores")

# Restricción única de la base -> qué dato ya existe, dicho para el usuario
UNIQUE_MESSAGES = {
    "usuarios_correo_electronico_key": "Ese correo ya está registrado. Inicia sesión o recupera tu contraseña.",
    "usuarios_google_sub_key": "Esa cuenta de Google ya está vinculada a otro usuario de Vincula.",
    "uq_usuarios_google_sub": "Esa cuenta de Google ya está vinculada a otro usuario de Vincula.",
    "egresados_numero_documento_key": "Ya existe una cuenta con ese número de documento (cédula).",
    "egresados_id_usuario_key": "Ese usuario ya tiene un perfil de egresado.",
    "empresas_nit_key": "Ya existe una empresa registrada con ese NIT.",
    "instituciones_nit_key": "Ya existe una institución registrada con ese NIT.",
    "instituciones_codigo_snies_key": "Ya existe una institución registrada con ese código SNIES.",
    "asesores_ies_id_usuario_key": "Ese usuario ya es asesor de una institución.",
    "reclutadores_empresa_id_usuario_key": "Ese usuario ya es reclutador de una empresa.",
    "vacantes_codigo_vacante_key": "Ya existe una vacante con ese código.",
    "uq_postulacion_vacante_egresado": "Ya te postulaste a esta vacante.",
    "reportes_vacante_id_vacante_id_reportante_key": "Ya reportaste esta vacante; el equipo de Vincula la está revisando.",
    "convenios_interinstitucionales_codigo_convenio_key": "Ya existe un convenio con ese código.",
    "uq_solicitud_convenio_abierta": "Ya hay una propuesta de convenio abierta con ese nombre entre estas dos partes.",
    "taxonomia_competencias_nombre_key": "Esa competencia ya existe en el catálogo.",
    "taxonomia_competencias_etiqueta_normalizada_key": "Esa competencia ya existe en el catálogo.",
    "registros_laborales_egresado_id_postulacion_key": "Esa contratación ya está registrada.",
}

# Nombre de columna -> cómo se llama en pantalla (para los casos genéricos)
FIELD_NAMES = {
    "correo_electronico": "correo", "numero_documento": "número de documento", "nit": "NIT",
    "codigo_snies": "código SNIES", "codigo_vacante": "código de la vacante", "nombre": "nombre",
    "telefono": "teléfono", "id_sede": "sede", "id_programa": "programa", "id_institucion": "institución",
}


def _db_error(exc: IntegrityError):
    """(sqlstate, restricción, columna, detalle) del error de PostgreSQL envuelto por SQLAlchemy."""
    orig = getattr(exc, "orig", None)
    pg = getattr(orig, "__cause__", None) or orig
    return (getattr(pg, "sqlstate", None) or getattr(orig, "pgcode", None),
            getattr(pg, "constraint_name", None), getattr(pg, "column_name", None),
            str(getattr(pg, "detail", "") or ""))


def integrity_message(exc: IntegrityError):
    """(código HTTP, mensaje) para un choque con las reglas de la base."""
    state, constraint, column, detail = _db_error(exc)
    if state == "23505":  # valor repetido
        if constraint in UNIQUE_MESSAGES:
            return 409, UNIQUE_MESSAGES[constraint]
        match = re.search(r"Key \(([^)]+)\)", detail)
        field = FIELD_NAMES.get(match.group(1), match.group(1)) if match else "ese dato"
        return 409, f"Ya existe un registro con el mismo {field}."
    if state == "23503":  # relación con otro registro
        if "is still referenced" in detail:
            table = re.search(r'from table "([^"]+)"', detail)
            what = table.group(1).replace("_", " ") if table else "otros registros"
            return 409, f"No se puede eliminar porque tiene registros asociados en {what}."
        match = re.search(r"Key \(([^)]+)\)", detail)
        field = FIELD_NAMES.get(match.group(1), match.group(1)) if match else "un dato relacionado"
        return 409, f"El valor de {field} indicado no existe o fue eliminado. Recarga la página e inténtalo de nuevo."
    if state == "23502":  # falta un dato obligatorio
        return 422, f"Falta un dato obligatorio: {FIELD_NAMES.get(column, column or 'un campo')}."
    if state == "23514":  # regla de la base
        return 422, f"Un dato no cumple las reglas permitidas ({constraint or 'validación'})."
    return 409, "Los datos chocan con información ya guardada. Revisa los campos e inténtalo de nuevo."


async def integrity_handler(request: Request, exc: IntegrityError):
    status, message = integrity_message(exc)
    logger.warning("Choque con la base en %s %s: %s", request.method, request.url.path, _db_error(exc))
    return JSONResponse(status_code=status, content={"detail": message})


async def validation_handler(request: Request, exc: ValidationError):
    # Datos validados dentro de una ruta (p. ej. el registro con diploma): mismo formato que FastAPI,
    # que la web ya traduce campo por campo
    return JSONResponse(status_code=422, content={"detail": jsonable_encoder(exc.errors(include_url=False))})


async def value_error_handler(request: Request, exc: ValueError):
    # Los servicios usan ValueError para avisos al usuario («El correo … ya se encuentra registrado»)
    return JSONResponse(status_code=400, content={"detail": str(exc) or "Algún dato enviado no es válido."})


async def unexpected_handler(request: Request, exc: Exception):
    ref = uuid.uuid4().hex[:8].upper()
    logger.exception("Error inesperado %s en %s %s", ref, request.method, request.url.path)
    return JSONResponse(status_code=500, content={
        "detail": f"Ocurrió un error inesperado en el servidor (referencia {ref}). Inténtalo de nuevo; "
                  "si se repite, comparte esta referencia con el equipo de Vincula."})


def register(app) -> None:
    app.add_exception_handler(IntegrityError, integrity_handler)
    app.add_exception_handler(ValidationError, validation_handler)
    app.add_exception_handler(ValueError, value_error_handler)
    app.add_exception_handler(Exception, unexpected_handler)
