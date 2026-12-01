"""
Lógica del Módulo Egresados (Perfil, Habilidades y Trazabilidad de Postulaciones en Vivo).
Mapeado a PostgreSQL / Supabase bajo arquitectura Monolito Modular Híbrido Asíncrono.
"""

import os
import uuid
from typing import Dict, Any, List, Optional
from datetime import date, datetime, timedelta, timezone
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from sqlalchemy.orm import selectinload

from app.modules.graduates.models import Egresado, AcademicoEgresado, ArchivoHojaVida
from app.modules.companies.media import public_image_url
from app.modules.institutions.models import ProgramaAcademico
from app.integrations.supabase_storage import SupabaseStorageService
from app.modules.vacancies_ats.models import (
    Postulacion,
    HistorialFasePostulacion,
    EntrevistaPostulacion,
    Vacante,
)
from app.modules.companies.models import Empresa, ReclutadorEmpresa
from app.modules.graduates.schemas import (
    GraduateProfileSchema,
    GraduateApplicationResponse,
    TimelineStep,
    RecruiterContact,
    InterviewDetail,
    SubmittedDocument,
    ApplicationHistoryItem,
)

PRIVATE_CV_BUCKET = "vincula-hojas-de-vida"


class GraduateService:

    PHASE_MAP = {
        "en_revision": 1,
        "preseleccionados": 2,
        "prueba_tecnica": 3,
        "entrevista": 3,
        "oferta_finalistas": 4,
        "contratado": 4,
        "descartados": 1,
    }

    PHASE_STATUS_LABELS = {
        "en_revision": "Postulación recibida en revisión curricular",
        "preseleccionados": "Preseleccionado / Requisitos base cumplidos",
        "prueba_tecnica": "Evaluación técnica y prueba práctica",
        "entrevista": "¡Entrevista agendada con el equipo de selección!",
        "oferta_finalistas": "¡Oferta formal recibida! Lista para revisión y firma",
        "contratado": "¡Contratación confirmada por la empresa!",
        "descartados": "Proceso de selección finalizado",
    }

    STAGE_DB_TO_UI = {
        "en_revision": "review",
        "preseleccionados": "preselected",
        "prueba_tecnica": "evaluation",
        "entrevista": "interview",
        "oferta_finalistas": "offer",
        "contratado": "hired",
        "descartados": "discarded"
    }

    @classmethod
    def _format_salary(cls, min_sal: Optional[float], max_sal: Optional[float], is_confidential: bool) -> str:
        if is_confidential:
            return "Salario Confidencial"
        if min_sal and max_sal:
            return f"${min_sal:,.0f} - ${max_sal:,.0f} COP".replace(",", ".")
        if min_sal:
            return f"Desde ${min_sal:,.0f} COP".replace(",", ".")
        if max_sal:
            return f"Hasta ${max_sal:,.0f} COP".replace(",", ".")
        return "A convenir según experiencia"

    @staticmethod
    def entrevista_a_mostrar(entrevistas, hoy: date):
        """La próxima vigente (programada o confirmada); si no hay, la última. Vienen ordenadas por fecha."""
        vigentes = [e for e in entrevistas if e.estado in ("programada", "confirmada") and e.fecha_entrevista >= hoy]
        return (vigentes[0], True) if vigentes else (entrevistas[-1], False)

    @classmethod
    def _build_application_dto(cls, p: Postulacion) -> GraduateApplicationResponse:
        vac = p.vacante
        emp = vac.empresa if vac else None
        rec = vac.reclutador if vac else None
        fase_db = str(p.fase_actual)

        phase_num = cls.PHASE_MAP.get(fase_db, 1)
        phase_label = cls.PHASE_STATUS_LABELS.get(fase_db, "En proceso de selección")
        stage_ui = cls.STAGE_DB_TO_UI.get(fase_db, "review")

        # Contacto del Reclutador
        recruiter_dto = None
        if rec:
            recruiter_dto = RecruiterContact(
                name=rec.nombre_completo,
                role=rec.cargo or "Reclutador",
                company=emp.nombre_comercial or emp.razon_social if emp else "Empresa Aliada",
                email=rec.correo_corporativo,
                phone=rec.telefono,
                avatar=rec.url_avatar,
                status="Estado no disponible"
            )

        interview_dto = None
        if hasattr(p, "entrevistas") and p.entrevistas:
            hoy = datetime.now(timezone(timedelta(hours=-5))).date()  # Colombia
            first_ent, proxima = cls.entrevista_a_mostrar(p.entrevistas, hoy)
            interview_dto = InterviewDetail(
                id=str(first_ent.id),
                date=first_ent.fecha_entrevista.strftime("%Y-%m-%d"),
                timeRange=first_ent.franja_horaria,
                modality=first_ent.modalidad,
                meetUrl=first_ent.url_reunion,
                objective=first_ent.objetivo,
                status=first_ent.estado,
                isUpcoming=proxima
            )

        # No existe una relación entre la postulación y un archivo concreto.
        # Mostrar un CV inventado aquí haría pasar un documento inexistente por enviado.
        doc_dto = None

        # Construcción dinámica de la línea de tiempo (Timeline)
        applied_date_str = p.postulado_en.strftime("%d %b %Y, %I:%M %p") if p.postulado_en else "Fecha registro"
        update_date_str = p.actualizado_en.strftime("%d %b %Y, %I:%M %p") if p.actualizado_en else applied_date_str

        timeline = [
            TimelineStep(
                step=1,
                title="Postulación registrada en el portal",
                date=applied_date_str,
                done=True,
                current=(phase_num == 1 and fase_db != "descartados")
            ),
            TimelineStep(
                step=2,
                title="Revisión curricular y requisitos de la vacante",
                date=update_date_str if phase_num >= 2 else "Pendiente de revisión",
                done=(phase_num >= 2),
                current=(phase_num == 2 and fase_db != "descartados")
            ),
            TimelineStep(
                step=3,
                title="Entrevista técnica / Evaluación de habilidades",
                date=interview_dto.date if interview_dto else (update_date_str if phase_num >= 3 else "Por programar"),
                done=(phase_num >= 3),
                current=(phase_num == 3 and fase_db != "descartados")
            ),
            TimelineStep(
                step=4,
                title="Oferta económica y suscripción de vinculación",
                date=update_date_str if phase_num >= 4 else "Fase final",
                done=(phase_num >= 4),
                current=(phase_num == 4 and fase_db != "descartados")
            )
        ]

        # Salarios
        salary_str = cls._format_salary(
            float(vac.salario_minimo) if vac and vac.salario_minimo else None,
            float(vac.salario_maximo) if vac and vac.salario_maximo else None,
            vac.salario_es_confidencial if vac else False
        )

        feedback = p.retroalimentacion_reclutador
        if not feedback and fase_db == "descartados" and p.motivo_descarte:
            feedback = f"Motivo informado: {p.motivo_descarte}"

        app_code = f"POST-{(p.postulado_en or datetime.now(timezone.utc)).year}-{str(p.id)[:6].upper()}"
        company_logo_url = public_image_url(emp.id, emp.url_logo, "logo") if emp else None
        company_cover_url = public_image_url(emp.id, emp.url_portada, "portada") if emp else None
        vacancy_cover_url = None
        if vac and getattr(vac, "tiene_portada", False):
            base = os.getenv("RENDER_EXTERNAL_URL", "").rstrip("/")
            version = int(vac.actualizado_en.timestamp()) if vac.actualizado_en else 1
            vacancy_cover_url = f"{base}/api/v1/vacantes/{vac.id}/portada?v={version}"

        return GraduateApplicationResponse(
            id=str(p.id),
            applicationCode=app_code,
            jobId=str(p.id_vacante),
            vacancyTitle=vac.titulo if vac else "Vacante",
            companyName=emp.nombre_comercial or emp.razon_social if emp else "Empresa Confidencial",
            companyShort=emp.nombre_comercial if emp else "Empresa",
            companySlug=str(emp.id) if emp else None,
            companyLogo=company_logo_url,
            companyLogoBg="bg-ink text-white",
            companyCover=vacancy_cover_url or company_cover_url,
            vacancyCover=vacancy_cover_url,
            companySector=emp.sector_economico if emp else "Tecnología",
            partnershipType=None,
            location=f"{vac.sede.ciudad}, {vac.sede.departamento}" if (vac and vac.sede) else "Ubicación no especificada",
            workMode=vac.modalidad if vac else "Presencial",
            salary=salary_str,
            salaryOffered=salary_str if phase_num >= 4 else None,
            contractType=vac.tipo_contrato if vac else "Término Indefinido",
            appliedAt=p.postulado_en.strftime("%Y-%m-%d") if p.postulado_en else datetime.now(timezone.utc).strftime("%Y-%m-%d"),
            lastUpdateAt=p.actualizado_en.strftime("%Y-%m-%d") if p.actualizado_en else datetime.now(timezone.utc).strftime("%Y-%m-%d"),
            phase=phase_num,
            stage=stage_ui,
            phaseStatusLabel=phase_label,
            phaseFeedback=feedback,
            estimatedStartDate=None,  # no se registra una fecha de ingreso
            recruiter=recruiter_dto,
            interview=interview_dto,
            submittedDocument=doc_dto,
            timeline=timeline,
            # Compatibilidad
            id_postulacion=str(p.id),
            id_vacante=str(p.id_vacante),
            cargo=vac.titulo if vac else "Vacante",
            empresa_nombre=emp.nombre_comercial or emp.razon_social if emp else "Empresa",
            fecha_postulacion=p.postulado_en.strftime("%Y-%m-%d") if p.postulado_en else None,
            fase_actual=fase_db,
            coincidencia_ia_porcentaje=int(float(p.porcentaje_afinidad)) if p.porcentaje_afinidad else None
        )

    @classmethod
    async def get_my_applications_async(
        cls,
        session: AsyncSession,
        user_id: str
    ) -> List[GraduateApplicationResponse]:
        """
        Consulta en tiempo real todas las postulaciones del egresado autenticado en PostgreSQL.
        """
        try:
            user_uuid = uuid.UUID(str(user_id))
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"codigo": "UUID_INVALIDO", "mensaje": "Identificador de usuario inválido."}
            )

        egresado = (await session.execute(
            select(Egresado).where(Egresado.id_usuario == user_uuid)
        )).scalar_one_or_none()

        if not egresado:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"codigo": "EGRESADO_NO_ENCONTRADO", "mensaje": "No se encontró el perfil de egresado para el usuario autenticado."}
            )

        postulaciones = (await session.execute(
            select(Postulacion)
            .where(Postulacion.id_egresado == egresado.id)
            .order_by(Postulacion.postulado_en.desc())
        )).scalars().all()

        return [cls._build_application_dto(p) for p in postulaciones]

    @classmethod
    async def get_application_detail_async(
        cls,
        session: AsyncSession,
        user_id: str,
        id_postulacion: str
    ) -> GraduateApplicationResponse:
        """
        Consulta el detalle profundo de una postulación individual para el egresado.
        """
        try:
            user_uuid = uuid.UUID(str(user_id))
            post_uuid = uuid.UUID(str(id_postulacion))
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"codigo": "UUID_INVALIDO", "mensaje": "Identificador UUID inválido."}
            )

        egresado = (await session.execute(
            select(Egresado).where(Egresado.id_usuario == user_uuid)
        )).scalar_one_or_none()

        if not egresado:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"codigo": "EGRESADO_NO_ENCONTRADO", "mensaje": "Perfil de egresado no encontrado."}
            )

        postulacion = (await session.execute(
            select(Postulacion).where(
                Postulacion.id == post_uuid,
                Postulacion.id_egresado == egresado.id
            )
        )).scalar_one_or_none()

        if not postulacion:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"codigo": "POSTULACION_NO_ENCONTRADA", "mensaje": "No se encontró la postulación o no pertenece a tu cuenta."}
            )

        return cls._build_application_dto(postulacion)

    @classmethod
    async def withdraw_application_async(
        cls,
        session: AsyncSession,
        user_id: str,
        id_postulacion: str
    ) -> Dict[str, Any]:
        """
        Retiro voluntario de una postulación por parte del egresado.
        Elimina la postulación, limpia sus tablas hijas mediante ON DELETE CASCADE
        y decrementa atómicamente el contador total_postulantes de la vacante.
        """
        try:
            user_uuid = uuid.UUID(str(user_id))
            post_uuid = uuid.UUID(str(id_postulacion))
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"codigo": "UUID_INVALIDO", "mensaje": "Identificador UUID inválido."}
            )

        egresado = (await session.execute(
            select(Egresado).where(Egresado.id_usuario == user_uuid)
        )).scalar_one_or_none()

        if not egresado:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"codigo": "EGRESADO_NO_ENCONTRADO", "mensaje": "Perfil de egresado no encontrado."}
            )

        postulacion = (await session.execute(
            select(Postulacion).where(
                Postulacion.id == post_uuid,
                Postulacion.id_egresado == egresado.id
            )
        )).scalar_one_or_none()

        if not postulacion:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"codigo": "POSTULACION_NO_ENCONTRADA", "mensaje": "No se encontró la postulación o no pertenece a tu cuenta."}
            )

        vacante = postulacion.vacante
        titulo_vacante = vacante.titulo if vacante else "la vacante"

        # Decrementar contador de la vacante
        if vacante:
            vacante.total_postulantes = max(0, (vacante.total_postulantes or 1) - 1)

        # Eliminar postulación
        await session.delete(postulacion)
        await session.commit()

        return {
            "success": True,
            "id_postulacion": str(post_uuid),
            "mensaje": f"Has retirado tu postulación para '{titulo_vacante}' exitosamente."
        }

    # El perfil se obtiene de los registros del usuario autenticado.
    @staticmethod
    async def get_profile_async(session: AsyncSession, user_id: str) -> GraduateProfileSchema:
        try:
            user_uuid = uuid.UUID(user_id)
        except (TypeError, ValueError):
            raise HTTPException(status_code=400, detail="Identificador de usuario inválido.")
        graduate = (await session.execute(select(Egresado).where(Egresado.id_usuario == user_uuid))).scalar_one_or_none()
        if graduate is None:
            raise HTTPException(status_code=404, detail="Perfil de egresado no encontrado.")

        academic = (await session.execute(
            select(AcademicoEgresado)
            .options(
                selectinload(AcademicoEgresado.programa).selectinload(ProgramaAcademico.facultad),
                selectinload(AcademicoEgresado.programa).selectinload(ProgramaAcademico.sede),
            )
            .where(AcademicoEgresado.id_egresado == graduate.id)
            .order_by(AcademicoEgresado.validado_por_ies.desc(), AcademicoEgresado.creado_en.desc())
        )).scalars().first()
        cvs = (await session.execute(
            select(ArchivoHojaVida).where(ArchivoHojaVida.id_egresado == graduate.id)
            .order_by(ArchivoHojaVida.es_predeterminado.desc(), ArchivoHojaVida.subido_en.desc())
        )).scalars().all()
        cv = cvs[0] if cvs else None
        cv_urls = {}
        private_prefix = f"/storage/v1/object/public/{PRIVATE_CV_BUCKET}/"
        for item in cvs:
            if private_prefix in item.url_archivo:
                path = item.url_archivo.split(private_prefix, 1)[1]
                cv_urls[item.id] = await SupabaseStorageService.create_signed_url(
                    PRIVATE_CV_BUCKET, path, expires_in=900,
                )
            else:
                cv_urls[item.id] = item.url_archivo
        approved = bool(
            academic
            and academic.estado_verificacion == "aprobado"
            and (
                academic.validado_por_ies
                or bool(getattr(academic, "sello_digital", None))
                or getattr(graduate, "estado", None) == "aprobado"
            )
        )
        programa = getattr(academic, "programa", None) if academic else None
        institucion = getattr(academic, "institucion", None) if academic else None
        facultad = getattr(programa, "facultad", None) if programa else None
        sede = (getattr(academic, "sede", None) or getattr(programa, "sede", None)) if academic else None
        sello_raw = getattr(academic, "sello_digital", None) if academic else None

        return GraduateProfileSchema(
            id=str(graduate.id), nombre_completo=graduate.nombre_completo,
            perfil_adicional=getattr(graduate, "perfil_adicional", None) or {},
            correo=graduate.correo_personal, telefono=graduate.telefono,
            departamento=graduate.departamento_residencia,
            ciudad=graduate.ciudad_residencia,
            institucion_nombre=getattr(institucion, "nombre_oficial", None) if institucion else None,
            carrera=getattr(programa, "nombre", None) if programa else graduate.titular_profesional,
            ano_graduacion=str(academic.ano_graduacion) if academic and getattr(academic, "ano_graduacion", None) else None,
            facultad_nombre=getattr(facultad, "nombre", None) if facultad else None,
            sede_nombre=getattr(sede, "nombre", None) if sede else None,
            nivel_formacion=(getattr(academic, "nivel_formacion", None) or getattr(programa, "nivel_formacion", None)) if academic else None,
            estado_verificacion=getattr(academic, "estado_verificacion", None) if academic else None,
            numero_acta_grado=getattr(academic, "numero_acta_grado", None) if approved else None,
            sello_digital_resumen=sello_raw[:16].upper() if (approved and sello_raw) else None,
            proyecto_grado=getattr(academic, "proyecto_grado", None) if academic else None,
            titulo_verificado=approved, sello_digital_activo=bool(approved and sello_raw),
            habilidades_tecnicas=[], experiencias=[],
            hoja_de_vida_pdf_url=cv_urls[cv.id] if cv else None,
            cvs=[{
                "id": str(item.id), "fileName": item.nombre_archivo,
                "size": item.tamano_kb * 1024,
                "uploadedAt": item.subido_en.date().isoformat() if item.subido_en else "",
                "primary": item.es_predeterminado,
                "url": cv_urls[item.id],
            } for item in cvs],
            url_avatar=getattr(graduate, "url_avatar", None),
            url_portada=getattr(graduate, "url_portada", None),
            titular_profesional=getattr(graduate, "titular_profesional", None),
            biografia=getattr(graduate, "biografia", None),
            disponible_para_trabajar=bool(getattr(graduate, "disponible_para_trabajar", False)),
            visibilidad_disponibilidad=getattr(graduate, "visibilidad_disponibilidad", None),
            aspiracion_salarial_min=getattr(graduate, "aspiracion_salarial_min", None),
            aspiracion_salarial_max=getattr(graduate, "aspiracion_salarial_max", None),
            dispuesto_a_reubicarse=bool(getattr(graduate, "dispuesto_a_reubicarse", False)),
        )
