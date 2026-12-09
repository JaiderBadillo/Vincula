import { experienceLabel, formatSalary } from '../data/companyVacanciesData.js';
import { daysUntil } from './formatters.js';

const API_BASE_URL = import.meta.env?.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';

/** Foto propia de la vacante; sin ella, cadena vacía. La versión cambia cuando se edita la vacante. */
export function vacancyCoverUrl(v) {
  return v?.portada_version ? `${API_BASE_URL}/vacantes/${v.id}/portada?v=${v.portada_version}` : '';
}

/** Vacante del servidor con todo lo que muestra la ficha de detalle. */
export function mapVacancyDetail(v) {
  const stack = Array.isArray(v.competencias) && v.competencias.length > 0
    ? v.competencias.map((c) => c.nombre)
    : (Array.isArray(v.habilidades_requeridas) ? v.habilidades_requeridas : []);
  const matchScore = v.porcentaje_afinidad ?? v.match_score ?? null;
  const matchReasons = [];

  if (v.motivo_recomendacion) {
    matchReasons.push(v.motivo_recomendacion);
  }
  if (Array.isArray(v.skills_match) && v.skills_match.length > 0) {
    matchReasons.push(`Coincides en competencias técnicas clave: ${v.skills_match.join(', ')}.`);
  }
  if (Array.isArray(v.missing_skills) && v.missing_skills.length > 0) {
    matchReasons.push(`Oportunidades de fortalecimiento sugeridas: ${v.missing_skills.join(', ')}.`);
  }

  return {
    id: v.id,
    vacancyCode: v.codigo_vacante || '',
    title: v.titulo,
    company: v.empresa_nombre || v.empresa?.nombre_comercial || '',
    companyShort: v.empresa_nombre || v.empresa?.nombre_comercial || '',
    companySlug: '',
    companyVerified: v.empresa_verificada === true,
    partnershipType: v.id_convenio ? 'Exclusiva de tu institución' : (v.etiqueta_badge || ''),
    sector: 'private',
    sectorLabel: v.empresa_verificada ? 'Empresa verificada' : '',
    category: v.categoria || '',
    companySector: v.empresa?.sector_economico || '',
    companySize: '',
    companyFounded: '',
    companyWebsite: v.empresa?.sitio_web || '',
    companyLogo: v.empresa_logo || v.empresa?.url_logo || null,
    companyCover: vacancyCoverUrl(v) || v.empresa_logo || '',
    companyLogoBg: 'bg-ink',
    workplacePhotos: [],
    companyAbout: v.empresa?.descripcion || '',
    location: v.ubicacion || (v.sede ? [v.sede.ciudad, v.sede.departamento].filter(Boolean).join(', ') : [v.ciudad, v.departamento].filter(Boolean).join(', ')),
    city: v.ciudad || v.sede?.ciudad || '',
    mode: v.modalidad || '',
    workModeDetail: [v.modalidad, v.jornada_laboral].filter(Boolean).join(' · '),
    salaryMin: v.salario_minimo || v.rango_salarial_min || 0,
    salaryMax: v.salario_maximo || v.rango_salarial_max || 0,
    salaryFormatted: v.salario_formateado || formatSalary(v.salario_minimo, v.salario_maximo, v.salario_es_confidencial) || 'A convenir',
    salaryPeriod: v.periodo_salario || 'Mensual',
    salaryNotes: '',
    contractType: v.tipo_contrato || '',
    workSchedule: v.jornada_laboral || '',
    seniority: experienceLabel(v.nivel_experiencia) === 'Sin definir' ? '' : experienceLabel(v.nivel_experiencia),
    experienceYears: experienceLabel(v.nivel_experiencia),
    experienceEquivalence:
      experienceLabel(v.nivel_experiencia) === 'Practicante / En formación'
        ? 'Aplica para etapa productiva / prácticas'
        : 'Según experiencia indicada por la empresa',
    summary: v.descripcion ? v.descripcion.slice(0, 160) : '',
    mission: v.descripcion || '',
    whatYouWillDo: v.responsabilidades || [],
    description: v.descripcion || '',
    stack,
    responsibilities: v.responsabilidades || [],
    requirements: { mandatory: v.requisitos || [], desirable: [] },
    benefits: (v.beneficios && v.beneficios.length > 0)
      ? v.beneficios.map((b) => ({ title: b, desc: '', icon: 'bx-check', color: 'bg-green/10 text-green' }))
      : [],
    openPositions: v.cupos_disponibles || 1,
    closingDate: v.fecha_cierre || '',
    applicantsCount: v.total_postulantes || 0,
    daysRemaining: v.fecha_cierre ? daysUntil(v.fecha_cierre) : null,
    postedTime: v.publicado_en ? new Date(v.publicado_en).toLocaleDateString('es-CO') : '',
    publishedDate: v.publicado_en ? v.publicado_en.slice(0, 10) : (v.fecha_publicacion || ''),
    publishedAt: v.publicado_en ? v.publicado_en.slice(0, 10) : (v.fecha_publicacion || ''),
    utsMatch: matchScore === null ? null : Math.round(matchScore),
    matchLevel: v.nivel_afinidad || null,
    utsMatchReasons: matchReasons,
    skillsMatch: v.skills_match || [],
    missingSkills: v.missing_skills || [],
    matchBadge: v.etiqueta_badge || (matchScore === null ? 'Afinidad no calculada' : `${Math.round(matchScore)}% Match`),
    matchScore: matchScore === null ? null : Math.round(matchScore),
    source: 'api',
  };
}
