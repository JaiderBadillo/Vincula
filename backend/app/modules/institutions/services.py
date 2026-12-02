"""
Lógica del Módulo IES (Sedes, Facultades, Programas Académicos SNIES, Asesores y Validación de Diplomas).
Conexión con PostgreSQL, Supabase Storage y Super Admin.
"""

from typing import List, Dict, Any, Optional
import uuid
import base64
import math
import hashlib
from datetime import datetime, timezone
from fastapi import HTTPException, status
from sqlalchemy import select, desc, func, update, delete, or_
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.config import settings
from app.core.graduate_photo import photo_url
from app.core.dependencies import restore_sessions, revoke_sessions
from app.core.security import get_password_hash
from app.integrations.supabase_storage import SupabaseStorageService
from app.models.iam import Usuario
from app.integrations.transactional_notifications import send_vincula_email
from app.modules.notifications import services as avisos
from app.models.graduates import Egresado, AcademicoEgresado
from app.models.institutions import (
    Institucion,
    DocumentoInstitucion,
    SedeInstitucion,
    Facultad,
    ProgramaAcademico,
    AsesorIES,
    AsignacionAsesorPrograma,
)
from app.modules.institutions.schemas import (
    ValidateGraduateRequest,
    ValidateDiplomaRequest,
    SelloDigitalResponse,
    RejectDiplomaRequest,
    RejectDiplomaResponse,
    DiplomaSecureUrlResponse,
    PaginatedGraduateValidationResponse,
    GraduatePendingValidationItem,
    SubsanarDocumentoIESRequest,
    SedeCreateRequest,
    SedeUpdateRequest,
    SedeResponse,
    FacultadCreateRequest,
    FacultadUpdateRequest,
    FacultadResponse,
    ProgramaCreateRequest,
    ProgramaUpdateRequest,
    ProgramaItemResponse,
    PaginatedProgramsResponse,
    AsesorCreateRequest,
    AsesorUpdateRequest,
    AsesorItemResponse,
    AsignacionResponse,
)
from app.models.superadmin import AuditoriaSuperadmin


class InstitutionService:

    # =========================================================================
    # 1. SEDES INSTITUCIONALES
    # =========================================================================

    @classmethod
    async def list_sedes(cls, session: AsyncSession, ies_id: str) -> List[SedeResponse]:
        val_uuid = uuid.UUID(str(ies_id))
        stmt = select(SedeInstitucion).where(SedeInstitucion.id_institucion == val_uuid).order_by(desc(SedeInstitucion.es_sede_principal), SedeInstitucion.nombre)
        res = await session.execute(stmt)
        sedes = res.scalars().all()

        return [
            SedeResponse(
                id=str(s.id),
                id_institucion=str(s.id_institucion),
                nombre=s.nombre,
                nombre_corto=s.nombre_corto,
                ciudad=s.ciudad,
                departamento=s.departamento,
                direccion=s.direccion,
                telefono=s.telefono,
                correo=s.correo,
                es_sede_principal=s.es_sede_principal,
                estado=s.estado,
                creado_en=s.creado_en.isoformat() if s.creado_en else ""
            )
            for s in sedes
        ]

    @classmethod
    async def create_sede(cls, session: AsyncSession, ies_id: str, payload: SedeCreateRequest) -> SedeResponse:
        val_uuid = uuid.UUID(str(ies_id))

        # Si se marca como sede principal, desmarcar cualquier otra sede principal de esta IES
        if payload.es_sede_principal:
            await session.execute(
                update(SedeInstitucion)
                .where(SedeInstitucion.id_institucion == val_uuid)
                .values(es_sede_principal=False)
            )

        nueva_sede = SedeInstitucion(
            id_institucion=val_uuid,
            nombre=payload.nombre.strip(),
            nombre_corto=payload.nombre_corto.strip() if payload.nombre_corto else None,
            ciudad=payload.ciudad.strip(),
            departamento=payload.departamento.strip(),
            direccion=payload.direccion.strip(),
            telefono=payload.telefono.strip() if payload.telefono else None,
            correo=payload.correo.strip() if payload.correo else None,
            es_sede_principal=payload.es_sede_principal,
            estado="activa"
        )
        session.add(nueva_sede)
        await session.commit()
        await session.refresh(nueva_sede)

        return SedeResponse(
            id=str(nueva_sede.id),
            id_institucion=str(nueva_sede.id_institucion),
            nombre=nueva_sede.nombre,
            nombre_corto=nueva_sede.nombre_corto,
            ciudad=nueva_sede.ciudad,
            departamento=nueva_sede.departamento,
            direccion=nueva_sede.direccion,
            telefono=nueva_sede.telefono,
            correo=nueva_sede.correo,
            es_sede_principal=nueva_sede.es_sede_principal,
            estado=nueva_sede.estado,
            creado_en=nueva_sede.creado_en.isoformat() if nueva_sede.creado_en else ""
        )

    @classmethod
    def _to_sede_response(cls, sede: SedeInstitucion) -> SedeResponse:
        return SedeResponse(
            id=str(sede.id),
            id_institucion=str(sede.id_institucion),
            nombre=sede.nombre,
            nombre_corto=sede.nombre_corto,
            ciudad=sede.ciudad,
            departamento=sede.departamento,
            direccion=sede.direccion,
            telefono=sede.telefono,
            correo=sede.correo,
            es_sede_principal=sede.es_sede_principal,
            estado=sede.estado,
            creado_en=sede.creado_en.isoformat() if sede.creado_en else "",
        )

    @classmethod
    async def update_sede(cls, session: AsyncSession, ies_id: str, sede_id: str, payload: SedeUpdateRequest) -> SedeResponse:
        try:
            val_ies, val_sede = uuid.UUID(str(ies_id)), uuid.UUID(str(sede_id))
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail={"codigo": "ID_SEDE_INVALIDO", "mensaje": "ID de sede inválido."})

        sede = (await session.execute(
            select(SedeInstitucion).where(SedeInstitucion.id == val_sede, SedeInstitucion.id_institucion == val_ies)
        )).scalar_one_or_none()
        if not sede:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"codigo": "SEDE_NO_ENCONTRADA", "mensaje": "La sede no existe en tu institución."})

        if payload.es_sede_principal:
            await session.execute(
                update(SedeInstitucion)
                .where(SedeInstitucion.id_institucion == val_ies, SedeInstitucion.id != val_sede)
                .values(es_sede_principal=False)
            )

        for field_name in ("nombre", "nombre_corto", "ciudad", "departamento", "direccion", "telefono", "correo", "estado"):
            val = getattr(payload, field_name)
            if val is not None:
                setattr(sede, field_name, val.strip() if isinstance(val, str) else val)
        if payload.es_sede_principal is not None:
            sede.es_sede_principal = payload.es_sede_principal

        await session.commit()
        await session.refresh(sede)
        return cls._to_sede_response(sede)

    @classmethod
    async def delete_sede(cls, session: AsyncSession, ies_id: str, sede_id: str) -> None:
        try:
            val_ies, val_sede = uuid.UUID(str(ies_id)), uuid.UUID(str(sede_id))
        except ValueError:
            val_ies = val_sede = None
        sede = (await session.execute(
            select(SedeInstitucion).where(SedeInstitucion.id == val_sede, SedeInstitucion.id_institucion == val_ies)
        )).scalar_one_or_none() if val_sede else None
        if not sede:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"codigo": "SEDE_NO_ENCONTRADA", "mensaje": "La sede no existe en tu institución."})

        programas = (await session.execute(
            select(func.count()).select_from(ProgramaAcademico).where(
                or_(ProgramaAcademico.id_sede == val_sede, ProgramaAcademico.sedes.any(SedeInstitucion.id == val_sede)),
                ProgramaAcademico.id_institucion == val_ies,
            )
        )).scalar() or 0
        if programas:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail={
                    "codigo": "SEDE_CON_PROGRAMAS",
                    "mensaje": f"No se puede eliminar la sede porque tiene {programas} programa(s) académico(s) asociados.",
                }
            )
        await session.delete(sede)
        await session.commit()

    # =========================================================================
    # 2. FACULTADES
    # =========================================================================

    @classmethod
    async def list_facultades(cls, session: AsyncSession, ies_id: str) -> List[FacultadResponse]:
        val_uuid = uuid.UUID(str(ies_id))
        stmt = select(Facultad).where(Facultad.id_institucion == val_uuid).order_by(Facultad.nombre)
        res = await session.execute(stmt)
        facultades = res.scalars().all()

        return [
            FacultadResponse(
                id=str(f.id),
                id_institucion=str(f.id_institucion),
                codigo=f.codigo,
                sigla=f.sigla,
                nombre=f.nombre,
                telefono=f.telefono,
                oficina=f.oficina,
                color_distintivo=f.color_distintivo,
                estado=f.estado,
                creado_en=f.creado_en.isoformat() if f.creado_en else ""
            )
            for f in facultades
        ]

    @classmethod
    async def create_facultad(cls, session: AsyncSession, ies_id: str, payload: FacultadCreateRequest) -> FacultadResponse:
        val_uuid = uuid.UUID(str(ies_id))
        cod_clean = payload.codigo.strip().upper()

        # Validar si el código ya existe para esta institución
        dup_stmt = select(Facultad).where(Facultad.id_institucion == val_uuid, Facultad.codigo == cod_clean)
        existing = (await session.execute(dup_stmt)).scalar_one_or_none()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "codigo": "CODIGO_FACULTAD_DUPLICADO",
                    "titulo": "Código de Facultad Ya en Uso",
                    "mensaje": f"Ya existe una facultad con el código '{cod_clean}' ({existing.nombre}) en tu institución.",
                    "motivo": "El código o sigla de cada facultad debe ser único para garantizar la clasificación curricular.",
                    "accion_sugerida": "Elige un código identificador diferente para la nueva facultad."
                }
            )

        nueva_fac = Facultad(
            id_institucion=val_uuid,
            codigo=cod_clean,
            sigla=payload.sigla.strip() if payload.sigla else None,
            nombre=payload.nombre.strip(),
            telefono=payload.telefono.strip() if payload.telefono else None,
            oficina=payload.oficina.strip() if payload.oficina else None,
            color_distintivo=payload.color_distintivo or "#00A86B",
            estado="activa"
        )
        session.add(nueva_fac)
        await session.commit()
        await session.refresh(nueva_fac)

        return FacultadResponse(
            id=str(nueva_fac.id),
            id_institucion=str(nueva_fac.id_institucion),
            codigo=nueva_fac.codigo,
            sigla=nueva_fac.sigla,
            nombre=nueva_fac.nombre,
            telefono=nueva_fac.telefono,
            oficina=nueva_fac.oficina,
            color_distintivo=nueva_fac.color_distintivo,
            estado=nueva_fac.estado,
            creado_en=nueva_fac.creado_en.isoformat() if nueva_fac.creado_en else ""
        )

    @classmethod
    def _to_facultad_response(cls, fac: Facultad) -> FacultadResponse:
        return FacultadResponse(
            id=str(fac.id),
            id_institucion=str(fac.id_institucion),
            codigo=fac.codigo,
            sigla=fac.sigla,
            nombre=fac.nombre,
            telefono=fac.telefono,
            oficina=fac.oficina,
            color_distintivo=fac.color_distintivo,
            estado=fac.estado,
            creado_en=fac.creado_en.isoformat() if fac.creado_en else "",
        )

    @classmethod
    async def update_facultad(cls, session: AsyncSession, ies_id: str, facultad_id: str, payload: FacultadUpdateRequest) -> FacultadResponse:
        try:
            val_ies, val_fac = uuid.UUID(str(ies_id)), uuid.UUID(str(facultad_id))
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail={"codigo": "ID_FACULTAD_INVALIDO", "mensaje": "ID de facultad inválido."})

        fac = (await session.execute(
            select(Facultad).where(Facultad.id == val_fac, Facultad.id_institucion == val_ies)
        )).scalar_one_or_none()
        if not fac:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"codigo": "FACULTAD_NO_ENCONTRADA", "mensaje": "La facultad no existe en tu institución."})

        if payload.codigo is not None:
            cod_clean = payload.codigo.strip().upper()
            if cod_clean != fac.codigo:
                dup = (await session.execute(
                    select(Facultad).where(Facultad.id_institucion == val_ies, Facultad.codigo == cod_clean, Facultad.id != val_fac)
                )).scalar_one_or_none()
                if dup:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail={"codigo": "CODIGO_FACULTAD_DUPLICADO", "mensaje": f"Ya existe otra facultad con el código '{cod_clean}'."},
                    )
            fac.codigo = cod_clean

        for field_name in ("sigla", "nombre", "telefono", "oficina", "color_distintivo", "estado"):
            val = getattr(payload, field_name)
            if val is not None:
                setattr(fac, field_name, val.strip() if isinstance(val, str) else val)

        await session.commit()
        await session.refresh(fac)
        return cls._to_facultad_response(fac)

    @classmethod
    async def delete_facultad(cls, session: AsyncSession, ies_id: str, facultad_id: str) -> None:
        try:
            val_ies, val_fac = uuid.UUID(str(ies_id)), uuid.UUID(str(facultad_id))
        except ValueError:
            val_ies = val_fac = None
        fac = (await session.execute(
            select(Facultad).where(Facultad.id == val_fac, Facultad.id_institucion == val_ies)
        )).scalar_one_or_none() if val_fac else None
        if not fac:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"codigo": "FACULTAD_NO_ENCONTRADA", "mensaje": "La facultad no existe en tu institución."})

        programas = (await session.execute(
            select(func.count()).select_from(ProgramaAcademico).where(
                ProgramaAcademico.id_facultad == val_fac,
                ProgramaAcademico.id_institucion == val_ies,
            )
        )).scalar() or 0
        if programas:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail={
                    "codigo": "FACULTAD_CON_PROGRAMAS",
                    "mensaje": f"No se puede eliminar la facultad porque tiene {programas} carrera(s) asociada(s).",
                }
            )
        await session.delete(fac)
        await session.commit()

    # =========================================================================
    # 3. PROGRAMAS ACADÉMICOS (SNIES)
    # =========================================================================

    @staticmethod
    def _campos_sede(prog) -> Dict[str, Any]:
        sedes = sorted(prog.sedes, key=lambda s: (s.id != prog.id_sede, s.nombre)) or ([prog.sede] if prog.sede else [])
        return {
            "id_sede": str(prog.id_sede),
            "sedes_ids": [str(s.id) for s in sedes],
            "nombre_sede": ", ".join(s.nombre for s in sedes) or "Sin sede",
        }

    @staticmethod
    async def _validar_sedes(session: AsyncSession, val_ies: uuid.UUID, ids: List[str]) -> list:
        """Devuelve las sedes pedidas, en el mismo orden; todas deben ser de la institución."""
        try:
            vals = list(dict.fromkeys(uuid.UUID(str(i)) for i in ids))
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail={"codigo": "ID_SEDE_INVALIDO", "mensaje": "El ID de la sede no es un UUID válido."})
        encontradas = {}
        if vals:
            res = await session.execute(
                select(SedeInstitucion).where(SedeInstitucion.id.in_(vals), SedeInstitucion.id_institucion == val_ies)
            )
            encontradas = {s.id: s for s in res.scalars().all()}
        if not vals or len(encontradas) != len(vals):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "codigo": "SEDE_NO_ENCONTRADA",
                    "titulo": "Sede Institucional No Válida",
                    "mensaje": "Selecciona al menos una sede registrada en tu institución.",
                }
            )
        return [encontradas[v] for v in vals]

    @classmethod
    async def list_programas(
        cls,
        session: AsyncSession,
        ies_id: str,
        id_facultad: Optional[str] = None,
        id_sede: Optional[str] = None,
        nivel_formacion: Optional[str] = None,
        estado: Optional[str] = None,
        page: int = 1,
        limit: int = 20
    ) -> PaginatedProgramsResponse:
        val_uuid = uuid.UUID(str(ies_id))

        # Query base con filtros
        base_filters = [ProgramaAcademico.id_institucion == val_uuid]
        if id_facultad and id_facultad != "all":
            try:
                base_filters.append(ProgramaAcademico.id_facultad == uuid.UUID(id_facultad))
            except ValueError:
                pass
        if id_sede and id_sede != "all":
            try:
                val_filtro = uuid.UUID(id_sede)
                base_filters.append(or_(ProgramaAcademico.id_sede == val_filtro, ProgramaAcademico.sedes.any(SedeInstitucion.id == val_filtro)))
            except ValueError:
                pass
        if nivel_formacion and nivel_formacion != "all":
            base_filters.append(ProgramaAcademico.nivel_formacion == nivel_formacion)
        if estado and estado != "all":
            base_filters.append(ProgramaAcademico.estado == estado)

        count_stmt = select(func.count(ProgramaAcademico.id)).where(*base_filters)
        total = (await session.execute(count_stmt)).scalar() or 0

        offset = max(0, (page - 1) * limit)
        stmt = (
            select(ProgramaAcademico)
            .options(
                selectinload(ProgramaAcademico.facultad),
                selectinload(ProgramaAcademico.sede),
                selectinload(ProgramaAcademico.asesores_asignados)
            )
            .where(*base_filters)
            .order_by(ProgramaAcademico.nombre)
            .offset(offset)
            .limit(limit)
        )
        res = await session.execute(stmt)
        programas = res.scalars().all()

        items: List[ProgramaItemResponse] = []
        for p in programas:
            items.append(
                ProgramaItemResponse(
                    id=str(p.id),
                    id_institucion=str(p.id_institucion),
                    id_facultad=str(p.id_facultad),
                    nombre_facultad=p.facultad.nombre if p.facultad else "Sin facultad",
                    **cls._campos_sede(p),
                    codigo_interno=p.codigo_interno,
                    codigo_snies=p.codigo_snies,
                    nombre=p.nombre,
                    nivel_formacion=p.nivel_formacion,
                    modalidad=p.modalidad,
                    duracion_semestres=p.duracion_semestres,
                    total_creditos=p.total_creditos,
                    nombre_director=p.nombre_director,
                    correo_director=p.correo_director,
                    estado_acreditacion=p.estado_acreditacion,
                    estado=p.estado,
                    total_asesores=len(p.asesores_asignados) if p.asesores_asignados else 0,
                    creado_en=p.creado_en.isoformat() if p.creado_en else ""
                )
            )

        total_pages = math.ceil(total / limit) if total > 0 else 1
        return PaginatedProgramsResponse(
            items=items,
            total=total,
            page=page,
            limit=limit,
            total_pages=total_pages
        )

    @classmethod
    async def get_programa_by_id(cls, session: AsyncSession, ies_id: str, program_id: str) -> ProgramaItemResponse:
        val_ies = uuid.UUID(str(ies_id))
        val_prog = uuid.UUID(str(program_id))

        stmt = (
            select(ProgramaAcademico)
            .options(
                selectinload(ProgramaAcademico.facultad),
                selectinload(ProgramaAcademico.sede),
                selectinload(ProgramaAcademico.asesores_asignados)
            )
            .where(ProgramaAcademico.id == val_prog, ProgramaAcademico.id_institucion == val_ies)
        )
        p = (await session.execute(stmt)).scalar_one_or_none()
        if not p:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"codigo": "PROGRAMA_NO_ENCONTRADO", "mensaje": f"Programa con ID {program_id} no encontrado en tu institución."}
            )

        return ProgramaItemResponse(
            id=str(p.id),
            id_institucion=str(p.id_institucion),
            id_facultad=str(p.id_facultad),
            nombre_facultad=p.facultad.nombre if p.facultad else "Sin facultad",
            **cls._campos_sede(p),
            codigo_interno=p.codigo_interno,
            codigo_snies=p.codigo_snies,
            nombre=p.nombre,
            nivel_formacion=p.nivel_formacion,
            modalidad=p.modalidad,
            duracion_semestres=p.duracion_semestres,
            total_creditos=p.total_creditos,
            nombre_director=p.nombre_director,
            correo_director=p.correo_director,
            estado_acreditacion=p.estado_acreditacion,
            estado=p.estado,
            total_asesores=len(p.asesores_asignados) if p.asesores_asignados else 0,
            creado_en=p.creado_en.isoformat() if p.creado_en else ""
        )

    @classmethod
    async def create_programa(cls, session: AsyncSession, ies_id: str, payload: ProgramaCreateRequest) -> ProgramaItemResponse:
        val_ies = uuid.UUID(str(ies_id))

        # 1. Validar existencia y pertenencia de la facultad
        try:
            val_fac = uuid.UUID(str(payload.id_facultad))
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"codigo": "ID_FACULTAD_INVALIDO", "mensaje": "El ID de la facultad no es un UUID válido."}
            )
        fac = (await session.execute(
            select(Facultad).where(Facultad.id == val_fac, Facultad.id_institucion == val_ies)
        )).scalar_one_or_none()
        if not fac:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "codigo": "FACULTAD_NO_ENCONTRADA",
                    "titulo": "Facultad No Válida para la Institución",
                    "mensaje": "La facultad seleccionada no existe o pertenece a otra institución.",
                    "motivo": "Todo programa debe adscribirse a una facultad formalmente constituida en la IES.",
                    "accion_sugerida": "Verifica las facultades creadas en tu institución y selecciona una válida."
                }
            )

        # 2. Validar existencia y pertenencia de las sedes
        sedes = await cls._validar_sedes(session, val_ies, payload.sedes_ids or ([payload.id_sede] if payload.id_sede else []))

        # 3. Validar duplicidad de código SNIES en la misma institución
        snies_clean = payload.codigo_snies.strip()
        dup_snies = (await session.execute(
            select(ProgramaAcademico).where(
                ProgramaAcademico.id_institucion == val_ies,
                ProgramaAcademico.codigo_snies == snies_clean
            )
        )).scalar_one_or_none()
        if dup_snies:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "codigo": "CODIGO_SNIES_DUPLICADO",
                    "titulo": "Código SNIES Ya Registrado en la Institución",
                    "mensaje": f"El código SNIES '{snies_clean}' ya está asignado al programa '{dup_snies.nombre}'.",
                    "motivo": "El código SNIES otorgado por el Ministerio de Educación Nacional es único para cada oferta académica.",
                    "accion_sugerida": "Coteja el número en la resolución del MEN o consulta el programa ya registrado."
                }
            )

        # 4. Crear el programa académico
        nuevo_prog = ProgramaAcademico(
            id_institucion=val_ies,
            id_facultad=val_fac,
            id_sede=sedes[0].id,
            sedes=sedes,
            codigo_interno=payload.codigo_interno.strip(),
            codigo_snies=snies_clean,
            nombre=payload.nombre.strip(),
            nivel_formacion=payload.nivel_formacion.strip(),
            modalidad=payload.modalidad.strip(),
            duracion_semestres=payload.duracion_semestres,
            total_creditos=payload.total_creditos,
            nombre_director=payload.nombre_director.strip() if payload.nombre_director else None,
            correo_director=payload.correo_director.strip() if payload.correo_director else None,
            estado_acreditacion=payload.estado_acreditacion or None,
            estado="activo"
        )
        session.add(nuevo_prog)
        await session.commit()
        await session.refresh(nuevo_prog)

        return ProgramaItemResponse(
            id=str(nuevo_prog.id),
            id_institucion=str(nuevo_prog.id_institucion),
            id_facultad=str(nuevo_prog.id_facultad),
            nombre_facultad=fac.nombre,
            id_sede=str(sedes[0].id),
            sedes_ids=[str(s.id) for s in sedes],
            nombre_sede=", ".join(s.nombre for s in sedes),
            codigo_interno=nuevo_prog.codigo_interno,
            codigo_snies=nuevo_prog.codigo_snies,
            nombre=nuevo_prog.nombre,
            nivel_formacion=nuevo_prog.nivel_formacion,
            modalidad=nuevo_prog.modalidad,
            duracion_semestres=nuevo_prog.duracion_semestres,
            total_creditos=nuevo_prog.total_creditos,
            nombre_director=nuevo_prog.nombre_director,
            correo_director=nuevo_prog.correo_director,
            estado_acreditacion=nuevo_prog.estado_acreditacion,
            estado=nuevo_prog.estado,
            total_asesores=0,
            creado_en=nuevo_prog.creado_en.isoformat() if nuevo_prog.creado_en else ""
        )

    @classmethod
    async def update_programa(
        cls,
        session: AsyncSession,
        ies_id: str,
        program_id: str,
        payload: ProgramaUpdateRequest
    ) -> ProgramaItemResponse:
        val_ies = uuid.UUID(str(ies_id))
        val_prog = uuid.UUID(str(program_id))

        prog = (await session.execute(
            select(ProgramaAcademico)
            .options(
                selectinload(ProgramaAcademico.facultad),
                selectinload(ProgramaAcademico.sede),
                selectinload(ProgramaAcademico.asesores_asignados)
            )
            .where(ProgramaAcademico.id == val_prog, ProgramaAcademico.id_institucion == val_ies)
        )).scalar_one_or_none()

        if not prog:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"codigo": "PROGRAMA_NO_ENCONTRADO", "mensaje": f"Programa con ID {program_id} no encontrado en tu institución."}
            )

        if payload.id_facultad is not None:
            try:
                val_fac = uuid.UUID(str(payload.id_facultad))
            except ValueError:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail={"codigo": "ID_FACULTAD_INVALIDO", "mensaje": "El ID de la facultad no es válido."})
            fac = (await session.execute(
                select(Facultad).where(Facultad.id == val_fac, Facultad.id_institucion == val_ies)
            )).scalar_one_or_none()
            if not fac:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail={"codigo": "FACULTAD_NO_ENCONTRADA", "mensaje": "La facultad seleccionada no existe en tu institución."})
            prog.id_facultad = val_fac

        nuevas_sedes = payload.sedes_ids if payload.sedes_ids is not None else ([payload.id_sede] if payload.id_sede else None)
        if nuevas_sedes is not None:
            sedes = await cls._validar_sedes(session, val_ies, nuevas_sedes)
            prog.id_sede = sedes[0].id
            prog.sedes = sedes

        if payload.codigo_snies is not None:
            snies_clean = payload.codigo_snies.strip()
            if snies_clean != prog.codigo_snies:
                dup = (await session.execute(
                    select(ProgramaAcademico).where(
                        ProgramaAcademico.id_institucion == val_ies,
                        ProgramaAcademico.codigo_snies == snies_clean,
                        ProgramaAcademico.id != val_prog,
                    )
                )).scalar_one_or_none()
                if dup:
                    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail={"codigo": "CODIGO_SNIES_DUPLICADO", "mensaje": f"El código SNIES '{snies_clean}' ya está asignado al programa '{dup.nombre}'."})
            prog.codigo_snies = snies_clean

        if payload.nombre is not None:
            prog.nombre = payload.nombre.strip()
        if payload.codigo_interno is not None:
            prog.codigo_interno = payload.codigo_interno.strip()
        if payload.nivel_formacion is not None:
            prog.nivel_formacion = payload.nivel_formacion.strip()
        if payload.duracion_semestres is not None:
            prog.duracion_semestres = payload.duracion_semestres
        if payload.total_creditos is not None:
            prog.total_creditos = payload.total_creditos
        if payload.modalidad is not None:
            prog.modalidad = payload.modalidad.strip()
        if payload.nombre_director is not None:
            prog.nombre_director = payload.nombre_director.strip()
        if payload.correo_director is not None:
            prog.correo_director = payload.correo_director.strip()
        if payload.estado_acreditacion is not None:
            prog.estado_acreditacion = payload.estado_acreditacion.strip()
        if payload.estado is not None:
            prog.estado = payload.estado.strip()

        await session.commit()
        session.expire(prog)
        return await cls.get_programa_by_id(session, ies_id, program_id)

    @classmethod
    async def delete_programa(cls, session: AsyncSession, ies_id: str, program_id: str) -> None:
        """Elimina un programa de la institución, con su malla. Se rechaza si tiene egresados registrados."""
        try:
            val_ies, val_prog = uuid.UUID(str(ies_id)), uuid.UUID(str(program_id))
        except ValueError:
            val_ies = val_prog = None
        prog = (await session.execute(
            select(ProgramaAcademico).where(ProgramaAcademico.id == val_prog, ProgramaAcademico.id_institucion == val_ies)
        )).scalar_one_or_none() if val_prog else None
        if not prog:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"codigo": "PROGRAMA_NO_ENCONTRADO", "mensaje": "El programa no existe en tu institución."}
            )
        egresados = (await session.execute(
            select(func.count()).select_from(AcademicoEgresado).where(AcademicoEgresado.id_programa == val_prog)
        )).scalar() or 0
        if egresados:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail={
                    "codigo": "PROGRAMA_CON_EGRESADOS",
                    "mensaje": f"No se puede eliminar: {egresados} registro(s) académico(s) de egresados pertenecen "
                               "a este programa. Puedes inactivarlo en su lugar.",
                }
            )
        await session.delete(prog)
        await session.commit()

    @classmethod
    async def toggle_programa_status(
        cls,
        session: AsyncSession,
        ies_id: str,
        program_id: str,
        nuevo_estado: Optional[str] = None
    ) -> ProgramaItemResponse:
        val_ies = uuid.UUID(str(ies_id))
        val_prog = uuid.UUID(str(program_id))

        prog = (await session.execute(
            select(ProgramaAcademico)
            .options(
                selectinload(ProgramaAcademico.facultad),
                selectinload(ProgramaAcademico.sede),
                selectinload(ProgramaAcademico.asesores_asignados)
            )
            .where(ProgramaAcademico.id == val_prog, ProgramaAcademico.id_institucion == val_ies)
        )).scalar_one_or_none()

        if not prog:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"codigo": "PROGRAMA_NO_ENCONTRADO", "mensaje": f"Programa con ID {program_id} no encontrado en tu institución."}
            )

        if nuevo_estado:
            prog.estado = nuevo_estado.strip()
        else:
            prog.estado = "inactivo" if prog.estado == "activo" else "activo"

        await session.commit()
        await session.refresh(prog)

        return ProgramaItemResponse(
            id=str(prog.id),
            id_institucion=str(prog.id_institucion),
            id_facultad=str(prog.id_facultad),
            nombre_facultad=prog.facultad.nombre if prog.facultad else None,
            **cls._campos_sede(prog),
            codigo_interno=prog.codigo_interno,
            codigo_snies=prog.codigo_snies,
            nombre=prog.nombre,
            nivel_formacion=prog.nivel_formacion,
            modalidad=prog.modalidad,
            duracion_semestres=prog.duracion_semestres,
            total_creditos=prog.total_creditos,
            nombre_director=prog.nombre_director,
            correo_director=prog.correo_director,
            estado_acreditacion=prog.estado_acreditacion,
            estado=prog.estado,
            total_asesores=len(prog.asesores_asignados) if prog.asesores_asignados else 0,
            creado_en=prog.creado_en.isoformat() if prog.creado_en else ""
        )

    # =========================================================================
    # 4. ASESORES Y ASIGNACIÓN A PROGRAMAS
    # =========================================================================

    @classmethod
    async def list_asesores(cls, session: AsyncSession, ies_id: str) -> List[AsesorItemResponse]:
        val_uuid = uuid.UUID(str(ies_id))
        stmt = (
            select(AsesorIES)
            .options(selectinload(AsesorIES.programas_asignados))
            .where(AsesorIES.id_institucion == val_uuid, AsesorIES.estado != "desvinculado")
            .order_by(AsesorIES.nombre_completo)
        )
        res = await session.execute(stmt)
        asesores = res.scalars().all()

        resultado: List[AsesorItemResponse] = []
        for a in asesores:
            p_ids = [str(ap.id_programa) for ap in a.programas_asignados] if a.programas_asignados else []
            sedes_list = [s.strip() for s in a.sedes_cobertura.split(",") if s.strip()] if getattr(a, "sedes_cobertura", None) else ([str(a.id_sede)] if a.id_sede else [])
            resultado.append(
                AsesorItemResponse(
                    id=str(a.id),
                    id_usuario=str(a.id_usuario),
                    nombre_completo=a.nombre_completo,
                    correo_institucional=a.correo_institucional,
                    telefono=a.telefono,
                    cargo=a.cargo or "",
                    estado=a.estado,
                    programas_asignados_count=len(p_ids),
                    programas_ids=p_ids,
                    sedes_ids=sedes_list,
                    creado_en=a.creado_en.isoformat() if a.creado_en else ""
                )
            )
        return resultado

    @classmethod
    async def create_asesor(cls, session: AsyncSession, ies_id: str, payload: AsesorCreateRequest) -> AsesorItemResponse:
        val_ies = uuid.UUID(str(ies_id))
        correo_clean = payload.correo.strip().lower()

        # 1. Validar que el correo no esté registrado
        existing_user = (await session.execute(
            select(Usuario).where(Usuario.correo_electronico == correo_clean)
        )).scalar_one_or_none()
        if existing_user:
            desvinculado = (await session.execute(
                select(AsesorIES).where(AsesorIES.id_usuario == existing_user.id, AsesorIES.id_institucion == val_ies,
                                        AsesorIES.estado == "desvinculado")
            )).scalar_one_or_none()
            if desvinculado:  # volver a vincular a la misma persona
                return await cls.update_asesor(session, ies_id, str(desvinculado.id), AsesorUpdateRequest(
                    estado="activo", password_nueva=payload.password, nombre_completo=payload.nombre_completo,
                    telefono=payload.telefono, cargo=payload.cargo or "", sedes_ids=payload.sedes_ids, id_sede=payload.id_sede))
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "codigo": "CORREO_YA_REGISTRADO",
                    "mensaje": f"El correo '{correo_clean}' ya tiene una cuenta asociada en la plataforma."
                }
            )

        # 2. Crear usuario con rol 'asesor_ies' para que acceda al portal de asesor
        hashed_pwd = get_password_hash(payload.password)
        nuevo_usuario = Usuario(
            correo_electronico=correo_clean,
            contrasena_hash=hashed_pwd,
            rol="asesor_ies",
            estado="activo"
        )
        session.add(nuevo_usuario)
        await session.flush()

        # 3. Validar sede / facultad si fueron suministradas y preparar cobertura multisede
        val_sede = uuid.UUID(str(payload.id_sede)) if payload.id_sede else None
        val_fac = uuid.UUID(str(payload.id_facultad)) if payload.id_facultad else None
        cobertura_str = ",".join(payload.sedes_ids) if payload.sedes_ids else (str(payload.id_sede) if payload.id_sede else None)

        nuevo_asesor = AsesorIES(
            id_usuario=nuevo_usuario.id,
            id_institucion=val_ies,
            id_sede=val_sede,
            id_facultad=val_fac,
            nombre_completo=payload.nombre_completo.strip(),
            correo_institucional=correo_clean,
            telefono=payload.telefono.strip() if payload.telefono else None,
            cargo=payload.cargo.strip() if payload.cargo else "",
            sedes_cobertura=cobertura_str,
            estado="activo"
        )
        session.add(nuevo_asesor)
        await session.commit()
        await session.refresh(nuevo_asesor)

        saved_sedes = [s.strip() for s in nuevo_asesor.sedes_cobertura.split(",") if s.strip()] if getattr(nuevo_asesor, "sedes_cobertura", None) else ([str(nuevo_asesor.id_sede)] if nuevo_asesor.id_sede else [])

        return AsesorItemResponse(
            id=str(nuevo_asesor.id),
            id_usuario=str(nuevo_asesor.id_usuario),
            nombre_completo=nuevo_asesor.nombre_completo,
            correo_institucional=nuevo_asesor.correo_institucional,
            telefono=nuevo_asesor.telefono,
            cargo=nuevo_asesor.cargo,
            estado=nuevo_asesor.estado,
            programas_asignados_count=0,
            programas_ids=[],
            sedes_ids=saved_sedes,
            creado_en=nuevo_asesor.creado_en.isoformat() if nuevo_asesor.creado_en else ""
        )

    @classmethod
    async def update_asesor(cls, session: AsyncSession, ies_id: str, asesor_id: str, payload: AsesorUpdateRequest) -> AsesorItemResponse:
        val_ies = uuid.UUID(str(ies_id))
        val_asesor = uuid.UUID(str(asesor_id))

        stmt = (
            select(AsesorIES)
            .options(selectinload(AsesorIES.programas_asignados))
            .where(AsesorIES.id == val_asesor, AsesorIES.id_institucion == val_ies)
        )
        asesor = (await session.execute(stmt)).scalar_one_or_none()
        if not asesor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"codigo": "ASESOR_NO_ENCONTRADO", "mensaje": f"Asesor con ID {asesor_id} no encontrado en tu institución."}
            )

        new_email = str(payload.correo_institucional).strip().lower() if payload.correo_institucional is not None else None
        if new_email and new_email != asesor.correo_institucional.lower():
            existing_user = (await session.execute(
                select(Usuario).where(func.lower(Usuario.correo_electronico) == new_email)
            )).scalar_one_or_none()
            if existing_user and existing_user.id != asesor.id_usuario:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail={"codigo": "CORREO_YA_REGISTRADO", "mensaje": "Ese correo ya pertenece a otra cuenta."}
                )

        if new_email or payload.password_nueva is not None or payload.estado is not None:
            user = (await session.execute(select(Usuario).where(Usuario.id == asesor.id_usuario))).scalar_one_or_none()
            if not user:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail={"codigo": "CUENTA_ASESOR_NO_ENCONTRADA", "mensaje": "No se encontró la cuenta de acceso del asesor."}
                )
            if payload.estado is not None and payload.estado.strip().lower() != "activo" and user.rol != "asesor_ies":
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail={"codigo": "CUENTA_ADMINISTRADORA", "mensaje": "La cuenta administradora de la institución no se puede suspender ni desvincular."}
                )
            if new_email and new_email != user.correo_electronico.lower():
                # El vínculo de Google pertenece al correo anterior.
                user.google_sub = None
            if new_email:
                user.correo_electronico = new_email
                asesor.correo_institucional = new_email
            if payload.password_nueva is not None:
                user.contrasena_hash = get_password_hash(payload.password_nueva)

        if payload.nombre_completo is not None:
            asesor.nombre_completo = payload.nombre_completo.strip()
        if payload.telefono is not None:
            asesor.telefono = payload.telefono.strip() if payload.telefono else None
        if payload.cargo is not None:
            asesor.cargo = payload.cargo.strip()
        if payload.estado is not None:
            asesor.estado = payload.estado.strip().lower()
            user.estado = "activo" if asesor.estado == "activo" else "suspendido"

        if payload.sedes_ids is not None:
            asesor.sedes_cobertura = ",".join(payload.sedes_ids) if payload.sedes_ids else None
        if payload.id_sede is not None:
            asesor.id_sede = uuid.UUID(str(payload.id_sede)) if payload.id_sede else None

        await session.commit()
        await session.refresh(asesor)
        if payload.estado is not None:
            # El token dura 24 h: sin esto una cuenta suspendida seguiría entrando.
            (restore_sessions if asesor.estado == "activo" else revoke_sessions)(asesor.id_usuario)

        p_ids = [str(ap.id_programa) for ap in asesor.programas_asignados] if asesor.programas_asignados else []
        sedes_list = [s.strip() for s in asesor.sedes_cobertura.split(",") if s.strip()] if getattr(asesor, "sedes_cobertura", None) else ([str(asesor.id_sede)] if asesor.id_sede else [])

        return AsesorItemResponse(
            id=str(asesor.id),
            id_usuario=str(asesor.id_usuario),
            nombre_completo=asesor.nombre_completo,
            correo_institucional=asesor.correo_institucional,
            telefono=asesor.telefono,
            cargo=asesor.cargo,
            estado=asesor.estado,
            programas_asignados_count=len(p_ids),
            programas_ids=p_ids,
            sedes_ids=sedes_list,
            creado_en=asesor.creado_en.isoformat() if asesor.creado_en else ""
        )

    @classmethod
    async def assign_asesor_to_program(
        cls,
        session: AsyncSession,
        ies_id: str,
        program_id: str,
        asesor_id: str
    ) -> AsignacionResponse:
        val_ies = uuid.UUID(str(ies_id))
        val_prog = uuid.UUID(str(program_id))
        val_asesor = uuid.UUID(str(asesor_id))

        # Verificar programa
        prog = (await session.execute(
            select(ProgramaAcademico).where(ProgramaAcademico.id == val_prog, ProgramaAcademico.id_institucion == val_ies)
        )).scalar_one_or_none()
        if not prog:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"codigo": "PROGRAMA_NO_ENCONTRADO", "mensaje": f"Programa con ID {program_id} no encontrado en tu institución."}
            )

        # Verificar asesor
        asesor = (await session.execute(
            select(AsesorIES).where(AsesorIES.id == val_asesor, AsesorIES.id_institucion == val_ies)
        )).scalar_one_or_none()
        if not asesor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"codigo": "ASESOR_NO_ENCONTRADO", "mensaje": f"Asesor con ID {asesor_id} no encontrado en tu institución."}
            )

        # Verificar si ya está asignado
        existing_assign = (await session.execute(
            select(AsignacionAsesorPrograma).where(
                AsignacionAsesorPrograma.id_asesor == val_asesor,
                AsignacionAsesorPrograma.id_programa == val_prog
            )
        )).scalar_one_or_none()

        if not existing_assign:
            nueva_asignacion = AsignacionAsesorPrograma(
                id_asesor=val_asesor,
                id_programa=val_prog
            )
            session.add(nueva_asignacion)
            await session.commit()

        return AsignacionResponse(
            success=True,
            mensaje=f"Asesor '{asesor.nombre_completo}' asignado exitosamente al programa '{prog.nombre}'.",
            id_asesor=str(val_asesor),
            id_programa=str(val_prog)
        )

    # =========================================================================
    # 5. RETROCOMPATIBILIDAD Y VALIDACIÓN DE DIPLOMAS (Fase 2 / Fase 3 Paso 2)
    # =========================================================================

    @classmethod
    async def get_programs_legacy(cls, session: AsyncSession, ies_id: str) -> List[Dict[str, Any]]:
        """Retorna la lista de programas en formato legacy para retrocompatibilidad con frontend."""
        try:
            val_uuid = uuid.UUID(str(ies_id))
            stmt = (
                select(ProgramaAcademico)
                .options(selectinload(ProgramaAcademico.facultad))
                .where(ProgramaAcademico.id_institucion == val_uuid)
                .order_by(ProgramaAcademico.nombre)
            )
            res = await session.execute(stmt)
            progs = res.scalars().all()
            if progs:
                return [
                    {
                        "id": str(p.id),
                        "nombre_programa": p.nombre,
                        "codigo_snies": p.codigo_snies,
                        "nivel_formacion": p.nivel_formacion,
                        "facultad": p.facultad.nombre if p.facultad else "Facultad Principal",
                        "activo": (p.estado == "activo")
                    }
                    for p in progs
                ]
        except Exception:
            pass

        return [
            {
                "id": "prog-001",
                "nombre_programa": "Ingeniería de Sistemas",
                "codigo_snies": "103241",
                "nivel_formacion": "Profesional Universitario",
                "facultad": "Facultad de Ciencias Naturales e Ingenierías",
                "activo": True
            },
            {
                "id": "prog-002",
                "nombre_programa": "Tecnología en Desarrollo de Software",
                "codigo_snies": "108754",
                "nivel_formacion": "Tecnológico",
                "facultad": "Facultad de Ciencias Naturales e Ingenierías",
                "activo": True
            },
            {
                "id": "prog-003",
                "nombre_programa": "Administración de Empresas",
                "codigo_snies": "104523",
                "nivel_formacion": "Profesional Universitario",
                "facultad": "Facultad de Ciencias Socioeconómicas",
                "activo": True
            }
        ]

    # =========================================================================
    # 5. COLA DE VALIDACIÓN INSTITUCIONAL DE DIPLOMAS Y SELLO DIGITAL (Fase 3 Paso 2)
    # =========================================================================

    @classmethod
    async def get_pending_graduates_paginated(
        cls,
        session: AsyncSession,
        ies_id: str,
        program_id: Optional[str] = None,
        estado_filtro: str = "todos",
        search: Optional[str] = None,
        page: int = 1,
        limit: int = 20
    ) -> PaginatedGraduateValidationResponse:
        """
        Bandeja paginada en servidor de validación de diplomas de egresados para la IES.
        Cumple RNF-02 (< 3 segundos) y garantiza aislamiento multi-tenant por institución.
        """
        try:
            val_ies = uuid.UUID(str(ies_id))
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"codigo": "ID_IES_INVALIDO", "mensaje": "El identificador de la institución no es un UUID válido."}
            )

        # 1. Base query uniendo academicos_egresado, egresados y programas_academicos
        stmt = (
            select(AcademicoEgresado, Egresado, ProgramaAcademico)
            .join(Egresado, AcademicoEgresado.id_egresado == Egresado.id)
            .outerjoin(ProgramaAcademico, AcademicoEgresado.id_programa == ProgramaAcademico.id)
            .where(AcademicoEgresado.id_institucion == val_ies)
        )

        # 2. Filtro por programa específico si se suministra
        if program_id and program_id not in ("all", "todos", ""):
            try:
                val_prog = uuid.UUID(str(program_id))
                stmt = stmt.where(AcademicoEgresado.id_programa == val_prog)
            except ValueError:
                pass

        # 3. Filtro por estado de verificación
        if estado_filtro and estado_filtro.lower() not in ("todos", "all"):
            filtro_clean = estado_filtro.strip().lower()
            if filtro_clean in ("con_observaciones", "observado", "rejected"):
                norm_st = "rechazado"
            elif filtro_clean in ("approved", "aprobados"):
                norm_st = "aprobado"
            elif filtro_clean in ("pending", "pendientes"):
                norm_st = "pendiente"
            else:
                norm_st = filtro_clean
            stmt = stmt.where(AcademicoEgresado.estado_verificacion == norm_st)

        # 4. Búsqueda por nombre de egresado, documento de identidad o programa
        if search and search.strip():
            patron = f"%{search.strip().lower()}%"
            stmt = stmt.where(
                (func.lower(Egresado.nombre_completo).like(patron)) |
                (func.lower(Egresado.numero_documento).like(patron)) |
                (func.lower(func.coalesce(ProgramaAcademico.nombre, "")).like(patron))
            )

        # 5. Conteo global por estado para pestañas de la bandeja institucional
        count_estados_stmt = (
            select(AcademicoEgresado.estado_verificacion, func.count(AcademicoEgresado.id))
            .where(AcademicoEgresado.id_institucion == val_ies)
            .group_by(AcademicoEgresado.estado_verificacion)
        )
        res_estados = (await session.execute(count_estados_stmt)).all()
        resumen = {"pendientes": 0, "aprobados": 0, "rechazados": 0, "total": 0}
        for st_name, count_n in res_estados:
            if st_name == "pendiente":
                resumen["pendientes"] += count_n
            elif st_name == "aprobado":
                resumen["aprobados"] += count_n
            elif st_name == "rechazado":
                resumen["rechazados"] += count_n
            resumen["total"] += count_n

        # 6. Total de items que cumplen los filtros actuales
        total_stmt = select(func.count()).select_from(stmt.subquery())
        total_items = (await session.execute(total_stmt)).scalar() or 0

        # 7. Paginación y orden cronológico inverso
        safe_limit = max(1, min(limit, 100))
        safe_page = max(1, page)
        offset_val = (safe_page - 1) * safe_limit

        stmt = stmt.order_by(desc(AcademicoEgresado.creado_en)).offset(offset_val).limit(safe_limit)
        filas = (await session.execute(stmt)).all()

        items: List[GraduatePendingValidationItem] = []
        for acad, egr, prog in filas:
            nom_arch = None
            if acad.diploma_cargado_por_egresado and acad.url_diploma_pdf:
                nom_arch = acad.url_diploma_pdf.split("/")[-1].split("?")[0]

            prog_nombre = prog.nombre if prog else (egr.titular_profesional or "Programa Académico")
            prog_snies = prog.codigo_snies if prog else "N/A"
            nivel_form = acad.nivel_formacion or (prog.nivel_formacion if prog else "Profesional Universitario")

            items.append(
                GraduatePendingValidationItem(
                    id_academico=str(acad.id),
                    id_egresado=str(egr.id),
                    id_institucion=str(acad.id_institucion),
                    id_programa=str(acad.id_programa),
                    nombre_completo=egr.nombre_completo,
                    foto=photo_url(egr),
                    correo_personal=egr.correo_personal,
                    telefono=egr.telefono,
                    tipo_documento=egr.tipo_documento,
                    numero_documento=egr.numero_documento,
                    codigo_estudiantil=egr.codigo_estudiantil,
                    carrera=prog_nombre,
                    nombre_programa=prog_nombre,
                    codigo_snies=prog_snies,
                    nivel_formacion=nivel_form,
                    ano_graduacion=acad.ano_graduacion,
                    periodo_graduacion=acad.periodo_graduacion,
                    promedio_ponderado=float(acad.promedio_ponderado) if acad.promedio_ponderado else None,
                    nombre_archivo_diploma=nom_arch,
                    url_diploma_pdf=acad.url_diploma_pdf if acad.diploma_cargado_por_egresado else None,
                    estado_verificacion=acad.estado_verificacion,
                    estado_validacion=acad.estado_verificacion,
                    validado_por_ies=acad.validado_por_ies,
                    numero_acta_grado=acad.numero_acta_grado,
                    numero_libro_folio=acad.numero_libro_folio,
                    fecha_grado=acad.fecha_grado.isoformat() if acad.fecha_grado else None,
                    fecha_verificacion=acad.fecha_verificacion.isoformat() if acad.fecha_verificacion else None,
                    sello_digital=acad.sello_digital,
                    motivo_rechazo=acad.motivo_rechazo,
                    creado_en=acad.creado_en.isoformat() if acad.creado_en else ""
                )
            )

        total_pages = math.ceil(total_items / safe_limit) if total_items > 0 else 1
        return PaginatedGraduateValidationResponse(
            items=items,
            total=total_items,
            page=safe_page,
            limit=safe_limit,
            total_pages=total_pages,
            resumen_estados=resumen
        )

    @classmethod
    async def get_diploma_secure_url(
        cls,
        session: AsyncSession,
        ies_id: str,
        identifier: str,
        expires_in: int = 3600
    ) -> DiplomaSecureUrlResponse:
        """
        Genera una URL firmada de descarga segura (3600 segundos) para el PDF del diploma.
        Aplica aislamiento multi-tenant verificando que el diploma pertenezca a la IES.
        """
        try:
            val_ies = uuid.UUID(str(ies_id))
            val_id = uuid.UUID(str(identifier))
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"codigo": "IDENTIFICADOR_INVALIDO", "mensaje": "Los identificadores suministrados no son UUID válidos."}
            )

        # Buscar registro académico y datos de contexto
        stmt = (
            select(AcademicoEgresado, Egresado, ProgramaAcademico, Institucion)
            .outerjoin(Egresado, AcademicoEgresado.id_egresado == Egresado.id)
            .outerjoin(ProgramaAcademico, AcademicoEgresado.id_programa == ProgramaAcademico.id)
            .outerjoin(Institucion, AcademicoEgresado.id_institucion == Institucion.id)
            .where((AcademicoEgresado.id == val_id) | (AcademicoEgresado.id_egresado == val_id))
        )
        row = (await session.execute(stmt)).first()
        if not row or not row[0]:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={
                    "codigo": "DIPLOMA_NO_ENCONTRADO",
                    "titulo": "Registro de Diploma No Encontrado",
                    "mensaje": f"No se encontró ningún registro académico con el identificador '{identifier}'."
                }
            )

        acad, egresado, programa, institucion = row

        # Candado de Aislamiento Multi-Tenant
        if acad.id_institucion != val_ies:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail={
                    "codigo": "ACCESO_DIPLOMA_DENEGADO",
                    "titulo": "Aislamiento Institucional Multi-Tenant",
                    "mensaje": "Este título y diploma pertenecen a otra institución educativa. No tienes autorización para visualizarlo.",
                    "por_que_ocurre": "Cada institución solo puede acceder a los expedientes y diplomas de sus propios programas y egresados."
                }
            )

        bucket = settings.SUPABASE_STORAGE_BUCKET_DIPLOMAS
        raw_url = acad.url_diploma_pdf if acad.diploma_cargado_por_egresado else ""

        if not raw_url or not raw_url.strip():
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={
                    "codigo": "DIPLOMA_SIN_ARCHIVO",
                    "titulo": "Diploma No Adjunto",
                    "mensaje": "El egresado no ha cargado ningún archivo soporte de diploma o acta de grado a la plataforma.",
                    "por_que_ocurre": "El egresado completó su registro pero no adjuntó archivo PDF de certificación."
                }
            )

        if raw_url.startswith(("/storage/mock/", "/storage/local-mock/", "/mock/")):
            raise HTTPException(status_code=404, detail="El diploma registrado es una referencia simulada; solicita el archivo original al egresado.")
        nombre_archivo = raw_url.split("/")[-1].split("?")[0]

        # Extraer path relativo si la URL incluye dominio de Supabase
        if f"/object/public/{bucket}/" in raw_url:
            path_in_bucket = raw_url.split(f"/object/public/{bucket}/")[-1]
        elif f"/object/sign/{bucket}/" in raw_url:
            path_in_bucket = raw_url.split(f"/object/sign/{bucket}/")[-1].split("?")[0]
        elif f"/{bucket}/" in raw_url:
            path_in_bucket = raw_url.split(f"/{bucket}/")[-1].split("?")[0]
        elif raw_url.startswith("http") and not raw_url.startswith(settings.SUPABASE_URL):
            raise HTTPException(status_code=404, detail="El diploma no está almacenado en el repositorio documental autorizado.")
        else:
            path_in_bucket = raw_url.lstrip("/")

        signed_url = await SupabaseStorageService.create_signed_url(
            bucket_name=bucket,
            file_path=path_in_bucket,
            expires_in=expires_in
        )

        return DiplomaSecureUrlResponse(
            id_academico=str(acad.id),
            nombre_archivo=nombre_archivo,
            url_segura=signed_url,
            expira_en_segundos=expires_in
        )

    @classmethod
    async def validate_graduate_diploma_db(
        cls,
        session: AsyncSession,
        ies_id: str,
        identifier: str,
        validator_user_id: Optional[str],
        validator_name: Optional[str],
        payload: ValidateDiplomaRequest
    ) -> SelloDigitalResponse:
        """
        Valida formalmente el diploma de un egresado otorgando el Sello Digital Institucional.
        Asigna número de acta, folio y libro de grado, y actualiza el estado del egresado a 'aprobado'.
        """
        try:
            val_ies = uuid.UUID(str(ies_id))
            val_id = uuid.UUID(str(identifier))
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"codigo": "IDENTIFICADOR_INVALIDO", "mensaje": "Los identificadores suministrados no son UUID válidos."}
            )

        stmt = (
            select(AcademicoEgresado, Egresado, ProgramaAcademico, Institucion)
            .join(Egresado, AcademicoEgresado.id_egresado == Egresado.id)
            .join(ProgramaAcademico, AcademicoEgresado.id_programa == ProgramaAcademico.id)
            .join(Institucion, AcademicoEgresado.id_institucion == Institucion.id)
            .where((AcademicoEgresado.id == val_id) | (AcademicoEgresado.id_egresado == val_id))
        )
        res = (await session.execute(stmt)).first()
        if not res:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"codigo": "DIPLOMA_NO_ENCONTRADO", "mensaje": f"No se encontró registro de diploma para '{identifier}'."}
            )

        acad, egr, prog, ies = res

        # Candado de Aislamiento Multi-Tenant
        if acad.id_institucion != val_ies:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail={
                    "codigo": "ACCESO_DIPLOMA_DENEGADO",
                    "titulo": "Aislamiento Institucional Multi-Tenant",
                    "mensaje": "No tienes autorización para validar títulos otorgados por otra institución de educación superior.",
                    "por_que_ocurre": "Cada institución solo puede certificar y otorgar sellos a sus propios programas académicos."
                }
            )

        if not acad.diploma_cargado_por_egresado or not acad.url_diploma_pdf or acad.url_diploma_pdf.startswith(("/mock/", "/storage/")):
            raise HTTPException(status_code=400, detail="No se puede verificar al egresado sin el diploma original adjunto.")

        # Candado de idempotencia: Diploma ya aprobado
        if acad.estado_verificacion == "aprobado":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "codigo": "DIPLOMA_YA_APROBADO",
                    "titulo": "Título Universitario Ya Certificado",
                    "mensaje": f"El diploma de '{egr.nombre_completo}' para el programa '{prog.nombre}' ya cuenta con Sello Digital Institucional.",
                    "motivo": (
                        f"Este título fue validado previamente el {acad.fecha_verificacion.strftime('%Y-%m-%d %H:%M UTC') if acad.fecha_verificacion else 'recientemente'} "
                        f"bajo el acta de grado '{acad.numero_acta_grado}' con el sello criptográfico {acad.sello_digital[:16] if acad.sello_digital else ''}... "
                        "No admite revalidación."
                    ),
                    "por_que_ocurre": "Por seguridad jurídica y trazabilidad académica, un diploma validado no puede ser alterado ni duplicado.",
                    "sello_digital_existente": acad.sello_digital,
                    "numero_acta_grado": acad.numero_acta_grado,
                    "accion_sugerida": "El título ya goza de plena validez institucional. Puedes consultar el sello digital o expedir la constancia."
                }
            )

        # Resolver número de acta
        num_acta = payload.numero_acta_grado or payload.numero_acta_o_registro or acad.numero_acta_grado
        if not num_acta:
            raise HTTPException(status_code=400, detail="Indica el número real del acta de grado antes de verificar el diploma.")
        num_folio = payload.numero_libro_folio or acad.numero_libro_folio

        # Parsear fecha de grado
        f_grado = None
        if payload.fecha_grado:
            try:
                f_grado = datetime.strptime(payload.fecha_grado.strip(), "%Y-%m-%d").date()
            except ValueError:
                raise HTTPException(status_code=422, detail="La fecha de grado debe tener el formato AAAA-MM-DD.")

        now_dt = datetime.now(timezone.utc)

        # Expedir Sello Digital Criptográfico (SHA-256)
        raw_sello = (
            f"VINCULA-SELLO-DIGITAL:{ies.nit}:{prog.codigo_snies}:{egr.numero_documento}:"
            f"{num_acta}:{num_folio or 'FOLIO-0'}:{now_dt.isoformat()}"
        )
        sello_hash = hashlib.sha256(raw_sello.encode("utf-8")).hexdigest()

        # Actualizar registro académico
        acad.estado_verificacion = "aprobado"
        acad.validado_por_ies = True
        acad.numero_acta_grado = num_acta
        acad.numero_libro_folio = num_folio
        if f_grado:
            acad.fecha_grado = f_grado
        acad.fecha_verificacion = now_dt
        acad.sello_digital = sello_hash
        acad.motivo_rechazo = None
        if validator_user_id:
            try:
                acad.verificado_por_usuario = uuid.UUID(str(validator_user_id))
            except ValueError:
                pass

        # Habilitar institucionalmente al egresado
        egr.estado = "aprobado"

        await session.commit()
        await session.refresh(acad)

        await avisos.notificar(
            session, [egr.id_usuario], "titulo_aprobado", "Tu título fue aprobado",
            f"{ies.nombre_oficial} validó tu diploma de {prog.nombre} y emitió tu sello digital.",
            "/dashboard/verificacion", commit=True)

        await send_vincula_email(
            "egresado_verificado", egr.correo_personal,
            nombre=egr.nombre_completo, institucion=ies.nombre_oficial,
            programa=prog.nombre, acta=acad.numero_acta_grado,
        )

        return SelloDigitalResponse(
            success=True,
            mensaje=f"Diploma validado exitosamente. Se ha expedido el Sello Digital Institucional para {egr.nombre_completo}.",
            id_academico=str(acad.id),
            id_egresado=str(egr.id),
            estado_verificacion="aprobado",
            numero_acta_grado=acad.numero_acta_grado,
            numero_libro_folio=acad.numero_libro_folio,
            fecha_grado=acad.fecha_grado.isoformat() if acad.fecha_grado else None,
            sello_digital=acad.sello_digital,
            fecha_emision_sello=acad.fecha_verificacion.isoformat() if acad.fecha_verificacion else now_dt.isoformat(),
            verificado_por=validator_name or "Secretaría General / Auditoría IES",
            institucion_emisora=ies.nombre_oficial,
            programa_academico=prog.nombre,
            codigo_snies=prog.codigo_snies
        )

    @classmethod
    async def reject_graduate_diploma_db(
        cls,
        session: AsyncSession,
        ies_id: str,
        identifier: str,
        validator_user_id: Optional[str],
        validator_name: Optional[str],
        payload: RejectDiplomaRequest
    ) -> RejectDiplomaResponse:
        """
        Rechaza u observa formalmente el diploma de un egresado por inconsistencias documentales.
        """
        try:
            val_ies = uuid.UUID(str(ies_id))
            val_id = uuid.UUID(str(identifier))
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"codigo": "IDENTIFICADOR_INVALIDO", "mensaje": "Los identificadores suministrados no son UUID válidos."}
            )

        stmt = select(AcademicoEgresado).where(
            (AcademicoEgresado.id == val_id) | (AcademicoEgresado.id_egresado == val_id)
        )
        acad = (await session.execute(stmt)).scalar_one_or_none()
        if not acad:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"codigo": "DIPLOMA_NO_ENCONTRADO", "mensaje": f"No se encontró registro de diploma para '{identifier}'."}
            )

        # Candado de Aislamiento Multi-Tenant
        if acad.id_institucion != val_ies:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail={
                    "codigo": "ACCESO_DIPLOMA_DENEGADO",
                    "titulo": "Aislamiento Institucional Multi-Tenant",
                    "mensaje": "No tienes autorización para observar diplomas radicados ante otra institución."
                }
            )

        # No se puede rechazar un diploma ya aprobado formalmente
        if acad.estado_verificacion == "aprobado":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "codigo": "DIPLOMA_YA_APROBADO_NO_RECHAZABLE",
                    "titulo": "Diploma Previamente Aprobado",
                    "mensaje": "El título ya cuenta con Sello Digital Institucional consolidado. No puede ser revocado directamente desde esta bandeja.",
                    "por_que_ocurre": "La anulación de un título otorgado requiere un proceso administrativo formal extraordinario."
                }
            )

        now_dt = datetime.now(timezone.utc)
        acad.estado_verificacion = "rechazado"
        acad.validado_por_ies = False
        acad.motivo_rechazo = payload.motivo_rechazo.strip()
        acad.fecha_verificacion = now_dt
        if validator_user_id:
            try:
                acad.verificado_por_usuario = uuid.UUID(str(validator_user_id))
            except ValueError:
                pass

        await session.commit()

        await avisos.notificar(
            session, await avisos.de_egresado(session, acad.id_egresado), "titulo_observado", "Tu diploma tiene observaciones",
            f"Tu institución observó el diploma: {payload.motivo_rechazo.strip()}", "/dashboard/verificacion", commit=True)

        return RejectDiplomaResponse(
            success=True,
            mensaje="Diploma observado/rechazado formalmente. Notificación de subsanación generada para el egresado.",
            id_academico=str(acad.id),
            id_egresado=str(acad.id_egresado),
            estado_verificacion="rechazado",
            motivo_rechazo=payload.motivo_rechazo.strip(),
            fecha_rechazo=now_dt.isoformat()
        )

    # Fallbacks síncronos de compatibilidad
    @classmethod
    async def subsanar_documento(
        cls,
        session: AsyncSession,
        ies_id: str,
        tipo_documento: str,
        nombre_archivo: str,
        file_bytes: Optional[bytes] = None,
        archivo_base64_o_url: Optional[str] = None,
        observaciones: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Subsanación estricta de documentos institucionales (MEN, SNIES, RUT) con higiene de Storage,
        máquina de estados y reinicio del reloj de 72 horas hábiles.
        """
        try:
            val_uuid = uuid.UUID(ies_id)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"codigo": "ID_IES_INVALIDO", "mensaje": "El identificador de la institución no es válido."}
            )

        stmt = select(Institucion).where(Institucion.id == val_uuid)
        ies = (await session.execute(stmt)).scalar_one_or_none()
        if not ies:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"codigo": "INSTITUCION_NO_ENCONTRADA", "mensaje": f"Institución con ID {ies_id} no encontrada."}
            )

        # REGLA 1: Solo en estado 'en_subsanacion'
        if ies.estado != "en_subsanacion":
            explicaciones_estado = {
                "pendiente": {
                    "titulo": "Institución en Verificación de Aval Ministerial (SLA 72h)",
                    "motivo": (
                        f"La institución '{ies.nombre_oficial}' (SNIES: {ies.codigo_snies}) radicó su solicitud y se encuentra "
                        "en proceso de validación ante el Ministerio de Educación Nacional por parte de los auditores de Vincula. "
                        "Durante este periodo de 72 horas hábiles, el expediente permanece bloqueado para evitar modificaciones concurrentes."
                    ),
                    "accion_sugerida": "Espera el dictamen de verificación de personería jurídica antes de subir nuevos documentos."
                },
                "aprobado": {
                    "titulo": "Institución Formalmente Acreditada",
                    "motivo": (
                        f"La institución '{ies.nombre_oficial}' ya superó satisfactoriamente la validación y cuenta con convenio marco activo. "
                        "Los soportes jurídicos radicados gozan de presunción de autenticidad institucional."
                    ),
                    "accion_sugerida": "Tu institución ya se encuentra habilitada para certificar egresados y gestionar convenios de prácticas."
                },
                "rechazado": {
                    "titulo": "Solicitud Institucional Rechazada",
                    "motivo": (
                        f"La solicitud de vinculación de '{ies.nombre_oficial}' fue denegada de manera definitiva por el Super Administrador "
                        "tras no evidenciarse personería jurídica o acreditación SNIES activa ante el MEN."
                    ),
                    "accion_sugerida": "Para consultas o apelaciones, escribe a la mesa institucional en convenios@vincula.com.co."
                }
            }

            info_estado = explicaciones_estado.get(
                ies.estado,
                {
                    "titulo": "Acción No Autorizada",
                    "motivo": f"La institución está en estado '{ies.estado}'. Solo se permite subsanar cuando existe un requerimiento formal.",
                    "accion_sugerida": "Espera una notificación de subsanación oficial del Super Admin."
                }
            )

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "codigo": "ESTADO_NO_SUBSANABLE",
                    "titulo": info_estado["titulo"],
                    "mensaje": f"No es posible subsanar documentos: La institución no se encuentra en estado de subsanación. Su estado actual es: '{ies.estado}'.",
                    "motivo": info_estado["motivo"],
                    "por_que_ocurre": info_estado["motivo"],
                    "estado_actual": ies.estado,
                    "estados_permitidos": ["en_subsanacion"],
                    "accion_sugerida": info_estado["accion_sugerida"]
                }
            )

        # REGLA 2: Candados por Documento Específico
        doc_stmt = select(DocumentoInstitucion).where(
            DocumentoInstitucion.id_institucion == val_uuid,
            DocumentoInstitucion.tipo_documento == tipo_documento
        )
        existing_doc = (await session.execute(doc_stmt)).scalar_one_or_none()

        if not existing_doc:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={
                    "codigo": "DOCUMENTO_NO_REGISTRADO",
                    "mensaje": f"No se encontró un documento previo de tipo '{tipo_documento}' para subsanar."
                }
            )

        if existing_doc.estado == "aprobado":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "codigo": "DOCUMENTO_YA_APROBADO",
                    "titulo": "Documento Institucional ya Aprobado",
                    "mensaje": f"El documento '{tipo_documento}' ya fue validado y aprobado formalmente. No puede ser sustituido.",
                    "motivo": (
                        f"El archivo institucional '{existing_doc.nombre_archivo}' ({tipo_documento}) ya fue verificado satisfactoriamente "
                        "ante las bases del MEN/SNIES y cuenta con visto bueno oficial. No admite modificaciones."
                    ),
                    "por_que_ocurre": "Los documentos institucionales aprobados están protegidos por trazabilidad académica y legal.",
                    "tipo_documento": tipo_documento,
                    "estado_documento": existing_doc.estado,
                    "accion_sugerida": "No modifiques este documento. Si existen otros documentos observados, subsana únicamente los marcados con 'requiere_subsanacion'."
                }
            )

        if existing_doc.estado != "requiere_subsanacion":
            obs_stmt = select(DocumentoInstitucion.tipo_documento).where(
                DocumentoInstitucion.id_institucion == val_uuid,
                DocumentoInstitucion.estado == "requiere_subsanacion"
            )
            docs_observados = (await session.execute(obs_stmt)).scalars().all()
            docs_txt = ", ".join([f"'{d}'" for d in docs_observados]) if docs_observados else "Ninguno"

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "codigo": "DOCUMENTO_NO_OBSERVADO",
                    "titulo": "Documento Institucional No Sujeto a Corrección",
                    "mensaje": f"El documento '{tipo_documento}' se encuentra en estado '{existing_doc.estado}' y no requiere subsanación.",
                    "motivo": (
                        f"El Super Admin no solicitó reemplazar el documento institucional '{tipo_documento}'. "
                        "La plataforma solo permite corregir los documentos que tienen observaciones pendientes."
                    ),
                    "por_que_ocurre": (
                        f"Intentaste subir '{tipo_documento}' (estado: '{existing_doc.estado}'), pero los documentos que actualmente "
                        f"requieren subsanación son: [{docs_txt}]."
                    ),
                    "tipo_documento": tipo_documento,
                    "estado_documento": existing_doc.estado,
                    "documentos_requeridos": docs_observados,
                    "accion_sugerida": (
                        f"Por favor sube la corrección únicamente para los documentos observados: [{docs_txt}]."
                        if docs_observados else "No hay documentos pendientes de corrección."
                    )
                }
            )

        # Exigir los bytes originales; nunca fabricar un documento de respaldo.
        if not file_bytes:
            try:
                file_bytes = base64.b64decode((archivo_base64_o_url or "").split(",")[-1], validate=True)
            except (ValueError, base64.binascii.Error):
                raise HTTPException(status_code=400, detail="Adjunta un PDF válido para subsanar el documento.")
        if not file_bytes.startswith(b"%PDF-"):
            raise HTTPException(status_code=400, detail="El archivo adjunto no es un PDF válido.")

        # REGLA 3: Higiene en Supabase Storage (Ruta determinista única con x-upsert: true)
        clean_ext = ".pdf" if not nombre_archivo.lower().endswith(".pdf") else ""
        nombre_guardado = f"{nombre_archivo}{clean_ext}"
        dest_path = f"instituciones/{ies_id}/{tipo_documento}.pdf"

        storage_res = await SupabaseStorageService.upload_document_pdf(
            bucket_name=settings.SUPABASE_STORAGE_BUCKET_DOCS,
            file_bytes=file_bytes,
            destination_path=dest_path
        )
        url_final = storage_res["url"]

        # Actualizar documento en PostgreSQL
        existing_doc.nombre_archivo = nombre_guardado
        existing_doc.url_archivo = url_final
        existing_doc.archivo_cargado_por_usuario = True
        existing_doc.tamano_kb = max(1, round(len(file_bytes) / 1024))
        existing_doc.subido_en = datetime.now(timezone.utc)
        existing_doc.estado = "subsanado"

        await session.flush()

        # REGLA 4: Reinicio del Reloj SLA de 72h al completar todos los documentos pendientes
        remaining_stmt = select(DocumentoInstitucion).where(
            DocumentoInstitucion.id_institucion == val_uuid,
            DocumentoInstitucion.estado == "requiere_subsanacion"
        )
        remaining_docs = (await session.execute(remaining_stmt)).scalars().all()
        cant_pendientes = len(remaining_docs)

        reinicio_sla = False
        if cant_pendientes == 0:
            ies.estado = "pendiente"
            ies.registrado_en = datetime.now(timezone.utc)
            reinicio_sla = True

        # Registrar en Auditoría Superadmin
        last_audit = (await session.execute(
            select(AuditoriaSuperadmin)
            .where(
                AuditoriaSuperadmin.id_entidad == val_uuid,
                AuditoriaSuperadmin.tipo_entidad == "institucion"
            )
            .order_by(desc(AuditoriaSuperadmin.registrado_en))
            .limit(1)
        )).scalar_one_or_none()

        auditor_id = last_audit.id_auditor if last_audit else None
        if not auditor_id:
            admin_u = (await session.execute(
                select(Usuario).where(Usuario.rol.in_(["superadmin_vincula", "superadmin"])).limit(1)
            )).scalar_one_or_none()
            if admin_u:
                auditor_id = admin_u.id

        if auditor_id:
            obs = f"Subsanado documento institucional '{tipo_documento}' ({nombre_guardado})."
            if reinicio_sla:
                obs += " Documentación institucional completada; IES reingresada a auditoría con reloj SLA de 72 horas reiniciado."
            else:
                obs += f" Aún quedan {cant_pendientes} documento(s) institucional(es) pendiente(s) de subsanar."

            audit_entry = AuditoriaSuperadmin(
                tipo_entidad="institucion",
                id_entidad=val_uuid,
                id_auditor=auditor_id,
                accion_realizada="subsanacion_radicada",
                observaciones_correccion=obs
            )
            session.add(audit_entry)

        await session.commit()

        return {
            "success": True,
            "mensaje": (
                "Subsanación completada. La institución ha reingresado a la cola de auditoría con reloj SLA de 72 horas reiniciado."
                if reinicio_sla
                else f"Documento '{tipo_documento}' subsanado con éxito. Aún restan {cant_pendientes} documento(s) por subsanar."
            ),
            "tipo_documento": tipo_documento,
            "archivo": nombre_guardado,
            "url": url_final,
            "nuevo_estado": ies.estado,
            "documentos_pendientes_subsanacion": cant_pendientes,
            "reloj_sla_reiniciado": reinicio_sla,
            "sla_horas_restantes": 72 if reinicio_sla else 0
        }
