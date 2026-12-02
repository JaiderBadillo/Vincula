"""
Router de Egresados - Perfil y Mis Postulaciones.
Endpoints oficiales bajo prefijo /api/v1/egresados
"""

import logging
from fastapi import APIRouter, Depends, HTTPException, Query, Response, status, UploadFile, File
from typing import Dict, Any, List
import json
import re
import uuid
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.integrations.supabase_storage import storage_object
from app.core.database import get_db
from app.core.config import settings
from app.core.graduate_photo import decode_photo, token_allows
from app.integrations.supabase_storage import SupabaseStorageService
from app.models.graduates import Egresado, AcademicoEgresado, ArchivoHojaVida
from app.core.dependencies import get_current_user, require_role
from app.modules.graduates.schemas import (
    GraduateProfileSchema,
    GraduateProfileUpdate,
    GraduateApplicationResponse,
    ApplicationHistoryItem
)
from app.modules.graduates.services import GraduateService

router = APIRouter(prefix="/egresados", tags=["Egresados - Perfil y Postulaciones"])
PRIVATE_CV_BUCKET = "vincula-hojas-de-vida"
logger = logging.getLogger(__name__)


def _get_user_id(current_user: Dict[str, Any]) -> str:
    """Extrae el UUID del usuario autenticado desde los claims del JWT ('sub' o 'user_id')."""
    uid = current_user.get("sub") or current_user.get("user_id") or current_user.get("id")
    if not uid:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"codigo": "TOKEN_INVALIDO", "mensaje": "Token no contiene identificador de usuario válido."}
        )
    return str(uid)


@router.get("/perfil", response_model=GraduateProfileSchema)
async def get_my_profile(
    current_user: Dict[str, Any] = Depends(require_role(["egresado"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Retorna el perfil integral del egresado autenticado.
    """
    return await GraduateService.get_profile_async(db, _get_user_id(current_user))


@router.patch("/perfil", response_model=GraduateProfileSchema)
async def update_my_profile(
    changes: GraduateProfileUpdate,
    current_user: Dict[str, Any] = Depends(require_role(["egresado"])),
    db: AsyncSession = Depends(get_db),
):
    user_id = uuid.UUID(_get_user_id(current_user))
    graduate = (await db.execute(select(Egresado).where(Egresado.id_usuario == user_id))).scalar_one_or_none()
    if graduate is None:
        raise HTTPException(status_code=404, detail="Perfil de egresado no encontrado.")
    fields = {
        "nombre_completo": "nombre_completo", "correo": "correo_personal",
        "telefono": "telefono", "ciudad": "ciudad_residencia",
        "titular_profesional": "titular_profesional", "biografia": "biografia",
        "url_avatar": "url_avatar", "url_portada": "url_portada",
        "disponible_para_trabajar": "disponible_para_trabajar",
        "visibilidad_disponibilidad": "visibilidad_disponibilidad",
        "aspiracion_salarial_min": "aspiracion_salarial_min",
        "aspiracion_salarial_max": "aspiracion_salarial_max",
        "dispuesto_a_reubicarse": "dispuesto_a_reubicarse",
        "perfil_adicional": "perfil_adicional",
    }
    for key, value in changes.model_dump(exclude_unset=True).items():
        if key == "perfil_adicional":
            allowed = {"photo", "cover", "links", "skills", "languages", "experience", "otherEducation", "preferences", "privacy", "alerts", "thesis"}
            if value is None or set(value) - allowed or len(json.dumps(value, ensure_ascii=False)) > 750_000:
                raise HTTPException(status_code=422, detail="El perfil adicional contiene datos no permitidos o supera el tamaño máximo.")
            previous = graduate.perfil_adicional or {}
            bad = (_experience_error(value.get("experience"), previous.get("experience"))
                   or _higher_education_error(value.get("otherEducation"), previous.get("otherEducation"), graduate.id))
            if bad:
                raise HTTPException(status_code=422, detail=bad)
            for image_key in ("photo", "cover"):
                image = value.get(image_key)
                if image is not None and (not isinstance(image, str) or len(image) > 350_000 or not (image.startswith("data:image/jpeg;base64,") or image.startswith("https://"))):
                    raise HTTPException(status_code=422, detail="La imagen del perfil debe ser JPEG o una URL HTTPS y no superar 350 KB.")
        if key in {"nombre_completo", "telefono", "ciudad"} and not str(value or "").strip():
            raise HTTPException(status_code=422, detail=f"{key} no puede quedar vacío.")
        if key in {"url_avatar", "url_portada"} and value and not value.startswith("https://"):
            raise HTTPException(status_code=422, detail="La imagen debe tener una URL HTTPS válida.")
        setattr(graduate, fields[key], value)
    await db.commit()
    return await GraduateService.get_profile_async(db, str(user_id))


def _experience_error(items: Any, stored: Any) -> str:
    """Motivo de rechazo de la experiencia laboral, o '' si está bien.

    Fechas en formato AAAA-MM (el del formulario). Lo que ya estaba guardado no se vuelve a juzgar:
    un dato viejo no debe impedir que la persona guarde el resto de su perfil.
    """
    if items is None:
        return ""
    if not isinstance(items, list):
        return "La experiencia laboral debe ser una lista."
    previous = stored if isinstance(stored, list) else []
    for item in items:
        if not isinstance(item, dict) or item in previous:
            continue
        start, end = str(item.get("start") or ""), str(item.get("end") or "")
        month = r"\d{4}-(0[1-9]|1[0-2])"
        if not re.fullmatch(month, start):
            return "Cada experiencia necesita un mes de inicio válido (AAAA-MM)."
        if item.get("current"):
            continue
        if not re.fullmatch(month, end):
            return "Indica el mes de fin de la experiencia o márcala como actual."
        if end < start:
            return f"La experiencia en «{item.get('role') or item.get('company') or 'tu cargo'}» termina antes de empezar."
    return ""


@router.get("/foto/{egresado_id}", include_in_schema=False)
async def graduate_photo(egresado_id: uuid.UUID, t: str = Query(..., max_length=600), db: AsyncSession = Depends(get_db)):
    """Foto subida por el egresado; el enlace firmado solo lo recibe quien ya puede verlo."""
    if not token_allows(t, egresado_id):
        raise HTTPException(status_code=404, detail="Foto no disponible.")
    extra = (await db.execute(select(Egresado.perfil_adicional).where(Egresado.id == egresado_id))).scalar_one_or_none()
    image = decode_photo((extra or {}).get("photo") if isinstance(extra, dict) else None)
    if not image:
        raise HTTPException(status_code=404, detail="Foto no disponible.")
    return Response(image[0], media_type=image[1], headers={"Cache-Control": "private, max-age=86400"})


HIGHER_EDUCATION = {"Especialización", "Maestría", "Doctorado", "Posgrado / Maestría"}


def _higher_education_error(items: Any, stored: Any, graduate_id) -> str:
    """Un posgrado nuevo o editado exige el PDF del título subido por este egresado, y nace sin verificar.

    Lo ya guardado no se vuelve a juzgar. La marca de verificación la pone el servidor: el egresado no
    puede declararse verificado (ninguna institución revisa todavía estos títulos).
    """
    if not isinstance(items, list):
        return ""
    previous = stored if isinstance(stored, list) else []
    for item in items:
        if not isinstance(item, dict) or item in previous or item.get("type") not in HIGHER_EDUCATION:
            continue
        diploma = item.get("diploma") if isinstance(item.get("diploma"), dict) else {}
        where = storage_object(diploma.get("url"))
        if not where or where[0] != settings.SUPABASE_STORAGE_BUCKET_DIPLOMAS or not where[1].startswith(f"posgrados/{graduate_id}/"):
            return f"Adjunta el PDF del título de «{item.get('degree') or item.get('type')}» para registrarlo."
        item["verificacion"] = "pendiente"
    return ""


@router.post("/perfil/titulos")
async def upload_degree_pdf(
    archivo_pdf: UploadFile = File(...),
    current_user: Dict[str, Any] = Depends(require_role(["egresado"])),
    db: AsyncSession = Depends(get_db),
):
    """PDF del título de un posgrado. Se guarda en el depósito privado de diplomas; el perfil lo enlaza al guardar."""
    graduate = await _own_graduate(db, current_user)
    payload = await archivo_pdf.read(10 * 1024 * 1024 + 1)
    if not payload.startswith(b"%PDF-") or len(payload) > 10 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="Adjunta el PDF del título (máximo 10 MB).")
    filename = (archivo_pdf.filename or "titulo.pdf").split("/")[-1].split("\\")[-1][:200]
    path = f"posgrados/{graduate.id}/{uuid.uuid4()}.pdf"
    stored = await SupabaseStorageService.upload_document_pdf(settings.SUPABASE_STORAGE_BUCKET_DIPLOMAS, payload, path)
    return {"url": stored["url"], "nombre": filename}


async def _own_graduate(db: AsyncSession, current_user: Dict[str, Any]) -> Egresado:
    graduate = (await db.execute(select(Egresado).where(Egresado.id_usuario == uuid.UUID(_get_user_id(current_user))))).scalar_one_or_none()
    if not graduate:
        raise HTTPException(status_code=404, detail="Perfil de egresado no encontrado.")
    return graduate


@router.post("/perfil/hojas-de-vida", response_model=GraduateProfileSchema)
async def upload_my_cv(
    archivo_pdf: UploadFile = File(...),
    current_user: Dict[str, Any] = Depends(require_role(["egresado"])),
    db: AsyncSession = Depends(get_db),
):
    graduate = await _own_graduate(db, current_user)
    current = (await db.execute(select(ArchivoHojaVida).where(ArchivoHojaVida.id_egresado == graduate.id))).scalars().all()
    if len(current) >= 4:
        raise HTTPException(status_code=400, detail="Puedes guardar hasta cuatro hojas de vida.")
    payload = await archivo_pdf.read(5 * 1024 * 1024 + 1)
    if not payload.startswith(b"%PDF-") or len(payload) > 5 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="Se requiere un PDF real de máximo 5 MB.")
    filename = (archivo_pdf.filename or "hoja-de-vida.pdf").split("/")[-1].split("\\")[-1][:200]
    if not filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="El archivo debe tener extensión PDF.")
    path = f"hojas-de-vida/{graduate.id}/{uuid.uuid4()}.pdf"
    stored = await SupabaseStorageService.upload_document_pdf(PRIVATE_CV_BUCKET, payload, path)
    db.add(ArchivoHojaVida(
        id_egresado=graduate.id, nombre_archivo=filename, url_archivo=stored["url"],
        tamano_kb=(len(payload) + 1023) // 1024, es_predeterminado=not current,
    ))
    await db.commit()
    return await GraduateService.get_profile_async(db, _get_user_id(current_user))


@router.delete("/perfil/hojas-de-vida/{cv_id}", response_model=GraduateProfileSchema)
async def delete_my_cv(
    cv_id: uuid.UUID,
    current_user: Dict[str, Any] = Depends(require_role(["egresado"])),
    db: AsyncSession = Depends(get_db),
):
    graduate = await _own_graduate(db, current_user)
    current = (await db.execute(select(ArchivoHojaVida).where(
        ArchivoHojaVida.id == cv_id, ArchivoHojaVida.id_egresado == graduate.id,
    ))).scalar_one_or_none()
    if not current:
        raise HTTPException(status_code=404, detail="Hoja de vida no encontrada.")
    was_primary = current.es_predeterminado
    stored = storage_object(current.url_archivo)
    await db.delete(current)
    if was_primary:
        remaining = (await db.execute(select(ArchivoHojaVida).where(ArchivoHojaVida.id_egresado == graduate.id, ArchivoHojaVida.id != cv_id))).scalars().first()
        if remaining:
            remaining.es_predeterminado = True
    await db.commit()
    if stored and not await SupabaseStorageService.delete_document(*stored):
        logger.warning("Hoja de vida borrada del perfil pero no de Storage: %s", stored[1])
    return await GraduateService.get_profile_async(db, _get_user_id(current_user))


@router.patch("/perfil/hojas-de-vida/{cv_id}/principal", response_model=GraduateProfileSchema)
async def set_my_primary_cv(
    cv_id: uuid.UUID,
    current_user: Dict[str, Any] = Depends(require_role(["egresado"])),
    db: AsyncSession = Depends(get_db),
):
    graduate = await _own_graduate(db, current_user)
    cvs = (await db.execute(select(ArchivoHojaVida).where(ArchivoHojaVida.id_egresado == graduate.id))).scalars().all()
    if not any(cv.id == cv_id for cv in cvs):
        raise HTTPException(status_code=404, detail="Hoja de vida no encontrada.")
    for cv in cvs:
        cv.es_predeterminado = cv.id == cv_id
    await db.commit()
    return await GraduateService.get_profile_async(db, _get_user_id(current_user))


@router.get("/mis-postulaciones", response_model=List[GraduateApplicationResponse])
async def get_my_applications(
    current_user: Dict[str, Any] = Depends(require_role(["egresado"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Retorna el historial en vivo de postulaciones del egresado autenticado desde PostgreSQL
    con el pipeline ATS Kanban, timeline de fases, estado de entrevista y datos de la vacante.
    """
    user_id = _get_user_id(current_user)
    return await GraduateService.get_my_applications_async(db, user_id)


@router.get("/mis-postulaciones/{id_postulacion}", response_model=GraduateApplicationResponse)
async def get_application_detail(
    id_postulacion: str,
    current_user: Dict[str, Any] = Depends(require_role(["egresado"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Retorna el detalle completo y estado en tiempo real de una postulación individual del egresado.
    """
    user_id = _get_user_id(current_user)
    return await GraduateService.get_application_detail_async(db, user_id, id_postulacion)


@router.delete("/mis-postulaciones/{id_postulacion}/retirar")
async def withdraw_application(
    id_postulacion: str,
    current_user: Dict[str, Any] = Depends(require_role(["egresado"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Permite al egresado retirar voluntariamente su postulación.
    Limpia en cascada el historial de fases y notas, y decrementa el contador de la vacante.
    """
    user_id = _get_user_id(current_user)
    return await GraduateService.withdraw_application_async(db, user_id, id_postulacion)


@router.post("/documentos/diploma")
async def upload_graduate_diploma(
    archivo_pdf: UploadFile = File(...),
    current_user: Dict[str, Any] = Depends(require_role(["egresado"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Permite al egresado autenticado subir o actualizar su archivo de diploma/acta de grado en PDF a Supabase Storage.
    """
    user_id = _get_user_id(current_user)
    try:
        user_uuid = uuid.UUID(user_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Identificador de usuario inválido.")

    # Buscar registro de egresado
    res = await db.execute(select(Egresado).where(Egresado.id_usuario == user_uuid))
    egresado = res.scalar_one_or_none()
    if not egresado:
        raise HTTPException(status_code=404, detail="Perfil de egresado no encontrado.")

    res_acad = await db.execute(
        select(AcademicoEgresado)
        .where(AcademicoEgresado.id_egresado == egresado.id)
        .order_by(AcademicoEgresado.creado_en.desc())
    )
    acad = res_acad.scalars().first()
    if not acad:
        raise HTTPException(status_code=404, detail="No hay un registro académico al cual adjuntar el diploma.")
    if acad.estado_verificacion == "aprobado":
        raise HTTPException(status_code=409, detail="Un diploma ya verificado no puede reemplazarse sin una nueva revisión.")

    file_bytes = await archivo_pdf.read()
    if not file_bytes or len(file_bytes) == 0:
        raise HTTPException(status_code=400, detail="El archivo adjunto está vacío.")

    clean_name = "".join(c for c in (archivo_pdf.filename or "diploma.pdf") if c.isalnum() or c in (".", "_", "-")).strip() or "diploma.pdf"
    if not clean_name.lower().endswith(".pdf"):
        clean_name += ".pdf"

    dest_path = f"diplomas/{egresado.id}/{uuid.uuid4()}/{clean_name}"
    storage_res = await SupabaseStorageService.upload_document_pdf(
        bucket_name=settings.SUPABASE_STORAGE_BUCKET_DIPLOMAS,
        file_bytes=file_bytes,
        destination_path=dest_path
    )

    acad.url_diploma_pdf = storage_res["url"]
    acad.diploma_cargado_por_egresado = True
    acad.estado_verificacion = "pendiente"
    acad.motivo_rechazo = None
    acad.fecha_verificacion = None
    acad.verificado_por_usuario = None
    await db.commit()

    return {
        "success": True,
        "mensaje": "Diploma cargado con éxito en Supabase Storage",
        "url": storage_res["url"],
        "nombre_archivo": clean_name
    }
