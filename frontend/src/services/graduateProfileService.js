import { authService, extractErrorMessage } from './authService.js';

const API_BASE_URL = import.meta.env?.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';

async function request(method, body) {
  const token = authService.getToken();
  if (!token) throw new Error('Debes iniciar sesión para consultar tu perfil.');
  const response = await fetch(`${API_BASE_URL}/egresados/perfil`, {
    method,
    headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
    ...(body ? { body: JSON.stringify(body) } : {}),
  });
  if (!response.ok) throw new Error(extractErrorMessage(await response.json().catch(() => null), 'No se pudo consultar tu perfil.'));
  return response.json();
}

async function cvRequest(method, suffix, file) {
  const token = authService.getToken();
  if (!token) throw new Error('Debes iniciar sesión para gestionar tu hoja de vida.');
  const body = file ? new FormData() : undefined;
  if (body) body.append('archivo_pdf', file);
  const response = await fetch(`${API_BASE_URL}/egresados/perfil/hojas-de-vida${suffix}`, {
    method, headers: { Authorization: `Bearer ${token}` }, body,
  });
  if (!response.ok) throw new Error(extractErrorMessage(await response.json().catch(() => null), 'No se pudo guardar la hoja de vida.'));
  return response.json();
}

// PDF del título de un posgrado: queda en el depósito privado de diplomas hasta guardar el registro.
async function uploadDegree(file) {
  const body = new FormData();
  body.append('archivo_pdf', file);
  const response = await fetch(`${API_BASE_URL}/egresados/perfil/titulos`, {
    method: 'POST', headers: { Authorization: `Bearer ${authService.getToken()}` }, body,
  });
  if (!response.ok) throw new Error(extractErrorMessage(await response.json().catch(() => null), 'No se pudo subir el PDF del título.'));
  return response.json();
}

// RF-005: reconoce competencias y datos de la hoja de vida; no guarda nada.
async function analyzeCv(file) {
  const body = new FormData();
  body.append('file', file);
  const response = await fetch(`${API_BASE_URL}/ia/chat/documento/analisis`, {
    method: 'POST', headers: { Authorization: `Bearer ${authService.getToken()}` }, body,
  });
  if (!response.ok) throw new Error(extractErrorMessage(await response.json().catch(() => null), 'No se pudo analizar la hoja de vida.'));
  return response.json();
}

export const graduateProfileService = {
  analyzeCv,
  uploadDegree,
  get: () => request('GET'),
  update: (fields) => request('PATCH', fields),
  uploadCv: (file) => cvRequest('POST', '', file),
  deleteCv: (id) => cvRequest('DELETE', `/${encodeURIComponent(id)}`),
  setPrimaryCv: (id) => cvRequest('PATCH', `/${encodeURIComponent(id)}/principal`),
};
