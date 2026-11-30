"""
Búsqueda y filtros del catálogo (RF-009, RF-028). Una sola definición para el catálogo y las recomendaciones;
se aplica en la consulta, antes de paginar o limitar. La consulta debe unir vacantes, empresas y sedes.
"""

from sqlalchemy import String, cast, exists, func, or_, select

from app.modules.companies.models import Empresa, SedeEmpresa
from app.modules.vacancies_ats.models import CompetenciaExigidaVacante, TaxonomiaCompetencia, Vacante


def catalog_conditions(q=None, modalidad=None, categoria=None, departamento=None, ciudad=None, salario_min=None,
                       salario_max=None, nivel_experiencia=None, contrato=None) -> list:
    conditions = []
    if modalidad:
        conditions.append(Vacante.modalidad == modalidad)
    if categoria:
        conditions.append(Vacante.categoria.ilike(f"%{categoria.strip()}%"))
    if nivel_experiencia:
        conditions.append(Vacante.nivel_experiencia.ilike(f"%{nivel_experiencia.strip()}%"))
    if contrato:
        conditions.append(Vacante.tipo_contrato.ilike(f"%{contrato.strip()}%"))
    if salario_min is not None or salario_max is not None:
        # Un salario confidencial no se compara: filtrarlo revelaría su rango.
        conditions.append(Vacante.salario_es_confidencial.isnot(True))
        if salario_min is not None:
            conditions.append(func.coalesce(Vacante.salario_maximo, Vacante.salario_minimo) >= salario_min)
        if salario_max is not None:
            conditions.append(func.coalesce(Vacante.salario_minimo, Vacante.salario_maximo) <= salario_max)
    if departamento:
        conditions.append(SedeEmpresa.departamento.ilike(f"%{departamento.strip()}%"))
    if ciudad:
        conditions.append(SedeEmpresa.ciudad.ilike(f"%{ciudad.strip()}%"))
    if q and q.strip():
        term = f"%{q.strip()}%"
        skill = exists(select(CompetenciaExigidaVacante.id_vacante)
                       .join(TaxonomiaCompetencia, TaxonomiaCompetencia.id == CompetenciaExigidaVacante.id_competencia)
                       .where(CompetenciaExigidaVacante.id_vacante == Vacante.id, TaxonomiaCompetencia.nombre.ilike(term)))
        conditions.append(or_(Vacante.titulo.ilike(term), Vacante.descripcion.ilike(term), Vacante.categoria.ilike(term),
                              cast(Vacante.requisitos, String).ilike(term), skill,
                              Empresa.nombre_comercial.ilike(term), Empresa.razon_social.ilike(term)))
    return conditions
