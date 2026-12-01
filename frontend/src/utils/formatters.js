export function formatApplicationDate(date) {
  if (!date) return '—';

  // "AAAA-MM-DD" es un día sin hora; un instante con hora ("…T14:05:00+00:00") se muestra en hora de Colombia
  const dayOnly = /^\d{4}-\d{2}-\d{2}$/.test(String(date));
  const instant = new Date(dayOnly ? `${date}T12:00:00Z` : date);
  if (Number.isNaN(instant.getTime())) return '—'; // una fecha ilegible no debe tumbar la vista

  const parts = new Intl.DateTimeFormat('es-CO', {
    day: 'numeric',
    month: 'short',
    year: 'numeric',
    timeZone: dayOnly ? 'UTC' : 'America/Bogota',
  }).formatToParts(instant);
  const values = Object.fromEntries(parts.map(({ type, value }) => [type, value]));

  return `${values.day} ${values.month.replace('.', '')} ${values.year}`;
}

/** "1 vacante" / "3 vacantes": el sustantivo concuerda con la cantidad. */
export function plural(n, one, many = `${one}s`) {
  return `${n} ${Number(n) === 1 ? one : many}`;
}

/** Iniciales de un nombre, sin contar el tratamiento: "Ing. Juan David Paredes" -> "JD". */
export function getInitials(name = '', fallback = 'U') {
  const words = String(name || '').split(/\s+/).filter((w) => w && !/^(ing|dr|dra|lic|mg|msc|esp|phd|prof|sr|sra|abg|arq|psic)\.?$/i.test(w));
  return words.slice(0, 2).map((w) => w[0]).join('').toUpperCase() || fallback;
}

const todayInColombia = () =>new Date().toLocaleDateString('en-CA', { timeZone: 'America/Bogota' });

/** Días de calendario hasta una fecha `YYYY-MM-DD`: 0 es hoy, negativo si ya pasó, null si no hay fecha. */
export function daysUntil(date, today = todayInColombia()) {
  if (!date) return null;
  const target = Date.parse(`${String(date).slice(0, 10)}T00:00:00Z`);
  if (Number.isNaN(target)) return null;
  return Math.round((target - Date.parse(`${today}T00:00:00Z`)) / 86400000);
}

/** Una entrevista (`YYYY-MM-DD`) cuenta como pasada desde el día siguiente a la cita. */
export function isPastInterview(date, today = todayInColombia()) {
  return Boolean(date) && date < today;
}

export function formatClosingLabel(daysRemaining) {
  if (daysRemaining == null || Number.isNaN(daysRemaining)) return 'Cierre por definir';
  if (daysRemaining < 0) return 'Convocatoria cerrada';
  if (daysRemaining === 0) return 'Cierra hoy';
  if (daysRemaining === 1) return 'Cierra en 1 día';
  return `Cierra en ${daysRemaining} días`;
}

export function formatInterviewDate(dateTime) {
  if (!dateTime) return 'Fecha por confirmar';

  const formattedDate = new Intl.DateTimeFormat('es-CO', {
    weekday: 'long',
    day: 'numeric',
    month: 'short',
    year: 'numeric',
    timeZone: 'America/Bogota',
  }).format(new Date(dateTime)).replace(/\sde\s/g, ' ');

  return `${formattedDate.charAt(0).toLocaleUpperCase('es-CO')}${formattedDate.slice(1)}`;
}

export function formatInterviewTime(dateTime) {
  if (!dateTime) return 'Hora por confirmar';

  return new Intl.DateTimeFormat('es-CO', {
    hour: 'numeric',
    minute: '2-digit',
    hour12: true,
    timeZone: 'America/Bogota',
  }).format(new Date(dateTime));
}

// NIT colombiano con dígito de verificación, p. ej. 900.531.210-3
export const NIT_PATTERN = /^\d{3}\.?\d{3}\.?\d{3}-?\d$/;
