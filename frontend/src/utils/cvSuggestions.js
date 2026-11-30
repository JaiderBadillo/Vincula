// Convierte el análisis de la hoja de vida en sugerencias que aún no están en el perfil, y aplica las elegidas.
export const MAX_SKILLS = 20;

const key = (value) => String(value || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').trim().toLowerCase();

export function buildSuggestions(analysis, profile) {
  const skills = new Set((profile.skills ?? []).map((s) => key(s.name)));
  const languages = new Set((profile.languages ?? []).map((l) => key(l.name)));
  const skill = (type) => (s) => ({ id: `${type}:${s.nombre}`, kind: 'skill', type, name: s.nombre, label: s.nombre, detail: s.evidencia });
  return [
    ...(analysis.tecnicas ?? []).map(skill('tech')),
    ...(analysis.blandas ?? []).map(skill('soft')),
  ]
    .filter((s) => !skills.has(key(s.name)))
    .concat(
      (analysis.idiomas ?? [])
        .filter((l) => !languages.has(key(l.nombre)))
        .map((l) => ({ id: `lang:${l.nombre}`, kind: 'language', name: l.nombre, level: l.nivel, label: `${l.nombre} ${l.nivel}`, detail: 'Idioma' })),
      Object.entries(analysis.enlaces ?? {})
        .filter(([field]) => !profile.links?.[field])
        .map(([field, url]) => ({ id: `link:${field}`, kind: 'link', field, url, label: url, detail: 'Enlace' })),
    );
}

export function applySuggestions(profile, chosen, now = Date.now()) {
  const room = Math.max(0, MAX_SKILLS - (profile.skills ?? []).length);
  const skills = chosen.filter((c) => c.kind === 'skill').slice(0, room);
  return {
    ...profile,
    // Nivel básico (1): la hoja de vida no dice el dominio; el egresado lo ajusta en Habilidades.
    skills: [...(profile.skills ?? []), ...skills.map((s, i) => ({ id: `s-${now}-${i}`, name: s.name, level: 1, type: s.type }))],
    languages: [
      ...(profile.languages ?? []),
      ...chosen.filter((c) => c.kind === 'language').map((l, i) => ({ id: `l-${now}-${i}`, name: l.name, level: l.level })),
    ],
    links: { ...profile.links, ...Object.fromEntries(chosen.filter((c) => c.kind === 'link').map((c) => [c.field, c.url])) },
  };
}
