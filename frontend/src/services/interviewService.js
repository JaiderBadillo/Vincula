import { authService, extractErrorMessage } from './authService.js';

const API_BASE_URL = import.meta.env?.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';

async function call(path, options = {}, fallback = 'No se pudieron cargar tus entrevistas.') {
  const res = await fetch(`${API_BASE_URL}/entrevistas${path}`, {
    ...options,
    headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${authService.getToken()}` },
  });
  const body = await res.json().catch(() => null);
  if (!res.ok) throw new Error(extractErrorMessage(body, fallback));
  return body;
}

export const interviewService = {
  /** Entrevistas propias entre dos fechas ISO (máximo 100 días). */
  list: (desde, hasta) => call(`/mias?desde=${desde}&hasta=${hasta}`),
  /** Nota compartida con la otra parte; vacía la borra. */
  saveNote: (id, nota) => call(`/${id}/nota`, { method: 'PUT', body: JSON.stringify({ nota }) }, 'No se pudo guardar la nota.'),
};
