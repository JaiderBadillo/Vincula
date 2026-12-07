/**
 * Servicio Centralizado de Autenticación, Registro y Conexión con FastAPI (Fase 1 - Paso 3)
 * Conecta los formularios del Frontend con los endpoints /api/v1/auth/*
 */

const API_BASE_URL = import.meta.env?.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';

export const AUTH_TOKEN_KEY = 'vincula.auth.token';
export const AUTH_USER_KEY = 'vincula.auth.user';

// Copias locales de datos de los portales (empresas, asesores, sedes, correos…).
// No incluye borradores, vacantes guardadas ni preferencias: solo existen en el navegador.
export const PORTAL_CACHE_PREFIXES = [
  'vincula.admin.companies',
  'vincula.admin.institutions',
  'vincula.institution.profile',
  'vincula.institution.campuses',
  'vincula.institution.faculties',
  'vincula.institution.programs',
  'vincula.institution.advisors',
  'vincula.company.profile',
  'vincula.company.recruiters',
  'vincula.company.talent_pool',
  'vincula.profile.v1',
];

const FIELD_NAMES_ES = {
  correo: 'Correo electrónico',
  email: 'Correo electrónico',
  password: 'Contraseña',
  contrasena: 'Contraseña',
  confirm_password: 'Confirmación de contraseña',
  nombre: 'Nombre completo',
  telefono: 'Teléfono',
  documento_identidad: 'Documento de identidad',
  numero_documento: 'Número de documento',
  tipo_documento: 'Tipo de documento',
  nit: 'NIT',
  razon_social: 'Razón social',
};

/**
 * Traduce un error individual de Pydantic/FastAPI a un mensaje amigable en español.
 */
function translatePydanticError(err) {
  if (!err || typeof err !== 'object') return null;

  const loc = Array.isArray(err.loc) ? err.loc : [];
  const fieldKey = loc.length > 0 ? String(loc[loc.length - 1]).toLowerCase() : '';
  const fieldName = FIELD_NAMES_ES[fieldKey] || fieldKey || 'El campo';

  const type = String(err.type || '');
  const msg = String(err.msg || '');
  const ctx = err.ctx || {};

  // Nuestros validadores del servidor (contraseña y otros) ya explican el motivo en español
  if (type === 'value_error' && msg.startsWith('Value error, ')) return msg.slice('Value error, '.length);

  // Validaciones de Contraseña
  if (fieldKey === 'password' || fieldKey === 'contrasena') {
    if (type === 'string_too_short' || msg.includes('at least')) {
      const min = ctx.min_length || 6;
      return `La contraseña debe tener al menos ${min} caracteres.`;
    }
    if (type === 'missing') {
      return 'Por favor ingresa tu contraseña.';
    }
  }

  // Validaciones de Correo
  if (fieldKey === 'correo' || fieldKey === 'email') {
    if (type.includes('value_error') || msg.includes('valid email')) {
      return 'Por favor ingresa un correo electrónico con formato válido.';
    }
    if (type === 'missing') {
      return 'Por favor ingresa tu correo electrónico.';
    }
  }

  // Reglas generales de campos Pydantic
  if (type === 'string_too_short') {
    return `${fieldName} debe tener al menos ${ctx.min_length || 1} caracteres.`;
  }
  if (type === 'string_too_long') {
    return `${fieldName} no puede exceder ${ctx.max_length} caracteres.`;
  }
  if (type === 'missing') {
    return `${fieldName} es un campo obligatorio.`;
  }
  if (msg.includes('at least')) {
    return `${fieldName} no cumple con la longitud mínima requerida.`;
  }
  if (msg.includes('valid email')) {
    return 'El formato del correo electrónico no es válido.';
  }

  return msg ? `${fieldName}: ${msg}` : null;
}

/**
 * Extrae y formatea mensajes de error enriquecidos provenientes de la API de FastAPI.
 * Muestra el por qué ocurre el error de forma clara para el usuario final.
 */
export function extractErrorMessage(errorData, fallback = 'Ha ocurrido un error inesperado.') {
  if (!errorData) return fallback;
  if (typeof errorData === 'string') return errorData;

  const detail = errorData.detail ?? errorData.mensaje ?? errorData.message;

  // 1. Si detail es una cadena directa
  if (typeof detail === 'string') {
    return detail;
  }

  // 2. Si detail es un Array (Típico de errores de validación 422 de Pydantic)
  if (Array.isArray(detail)) {
    const translatedMessages = detail
      .map(translatePydanticError)
      .filter(Boolean);

    if (translatedMessages.length > 0) {
      return translatedMessages.join(' · ');
    }
  }

  // 3. Si detail es un objeto estructurado
  if (typeof detail === 'object' && detail !== null) {
    if (detail.mensaje && detail.motivo) {
      const sugerencia = detail.accion_sugerida ? ` → ${detail.accion_sugerida}` : '';
      return `${detail.mensaje} (${detail.motivo})${sugerencia}`;
    }
    if (detail.mensaje) return detail.mensaje;
    if (detail.motivo) return detail.motivo;
    if (detail.msg) return translatePydanticError(detail) || detail.msg;
  }

  return fallback;
}

class AuthService {
  /**
   * Obtener token JWT almacenado
   */
  getToken() {
    try {
      return localStorage.getItem(AUTH_TOKEN_KEY) || null;
    } catch {
      return null;
    }
  }

  /**
   * Obtener usuario actual almacenado
   */
  getCurrentUser() {
    try {
      const user = localStorage.getItem(AUTH_USER_KEY);
      return user ? JSON.parse(user) : null;
    } catch {
      return null;
    }
  }

  /**
   * Saber si hay una sesión activa
   */
  isAuthenticated() {
    return Boolean(this.getToken());
  }

  /**
   * Cerrar sesión y limpiar almacenamiento local
   */
  logout() {
    // Revoca el token de refresco en el servidor; keepalive: se completa aunque la página cambie enseguida.
    try {
      globalThis.window?.fetch(`${API_BASE_URL}/auth/logout`, { method: 'POST', credentials: 'include', keepalive: true })
        ?.catch(() => {});
    } catch {
      // sin red: el token de acceso vence solo en 900 s
    }
    try {
      localStorage.removeItem(AUTH_TOKEN_KEY);
      localStorage.removeItem(AUTH_USER_KEY);
      Object.keys(localStorage)
        .filter((key) => PORTAL_CACHE_PREFIXES.some((prefix) => key.startsWith(prefix)))
        .forEach((key) => localStorage.removeItem(key));
      if (typeof window !== 'undefined') {
        window.dispatchEvent(new CustomEvent('vincula:profile-updated', { detail: null }));
      }
    } catch {
      // noop
    }
  }

  /**
   * Guardar sesión tras login exitoso
   */
  saveSession(tokenResponse) {
    if (!tokenResponse) return;
    try {
      localStorage.setItem(AUTH_TOKEN_KEY, tokenResponse.access_token);
      localStorage.setItem(
        AUTH_USER_KEY,
        JSON.stringify({
          id: tokenResponse.user_id,
          nombre: tokenResponse.nombre,
          correo: tokenResponse.correo,
          rol: tokenResponse.rol,
          estado_validacion: tokenResponse.estado_validacion,
          id_entidad: tokenResponse.id_entidad,
        })
      );
    } catch (e) {
      console.warn('No se pudo guardar la sesión en localStorage:', e);
    }
  }

  /**
   * Iniciar sesión multi-rol contra FastAPI / Supabase PostgreSQL
   */
  async login(correo, password) {
    const trimmedEmail = correo.trim().toLowerCase();
    
    const response = await fetch(`${API_BASE_URL}/auth/login`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        correo: trimmedEmail,
        password: password,
      }),
    });

    if (!response.ok) {
      let errorMessage = 'Error al iniciar sesión.';
      try {
        const errorData = await response.json();
        errorMessage = extractErrorMessage(errorData, errorMessage);
      } catch {
        if (response.status === 401) {
          errorMessage = 'Correo electrónico o contraseña incorrectos.';
        }
      }
      const err = new Error(errorMessage);
      err.status = response.status;
      throw err;
    }

    const data = await response.json();
    this.saveSession(data);
    return data;
  }

  /**
   * Inicio de sesión y registro automático con Google Identity Services
   * @param {string|Object} authPayload Credential JWT o { credential, access_token }
   */
  async loginWithGoogle(authPayload) {
    const payload =
      typeof authPayload === 'string'
        ? { credential: authPayload }
        : authPayload;

    const response = await fetch(`${API_BASE_URL}/auth/google`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(payload),
    });

    if (!response.ok) {
      let errorMessage = 'Error al autenticar con Google.';
      let errorData = null;
      try {
        errorData = await response.json();
        errorMessage = extractErrorMessage(errorData, errorMessage);
      } catch {
        // noop
      }
      const err = new Error(errorMessage);
      err.status = response.status;
      err.data = errorData?.detail || errorData;
      throw err;
    }

    const data = await response.json();
    this.saveSession(data);
    return data;
  }

  /**
   * Consultar datos del usuario autenticado (/auth/me)
   */
  async getMe() {
    const token = this.getToken();
    if (!token) throw new Error('No hay sesión activa.');

    const response = await fetch(`${API_BASE_URL}/auth/me`, {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    });

    if (!response.ok) {
      throw new Error('Sesión expirada o inválida.');
    }

    return await response.json();
  }

  /**
   * Registro de Empresa con subida de PDFs de auditoría a Supabase Storage
   * @param {Object} data Datos corporativos
   * @param {Object} files Archivos { camaraComercio, rut, cedulaRepLegal }
   */
  async registerCompany(data, files = {}) {
    const formData = new FormData();

    // Campos de texto obligatorios
    formData.append('razon_social', data.legalName?.trim() || '');
    formData.append('nombre_comercial', data.commercialName?.trim() || data.legalName?.trim() || '');
    formData.append('nit', data.nit?.trim() || '');
    if (data.ciiuCode) formData.append('codigo_ciiu', data.ciiuCode.trim());
    if (data.ciiuDesc) formData.append('descripcion_ciiu', data.ciiuDesc.trim());
    formData.append('sector_economico', data.sector);
    formData.append('tamano_empresa', data.companySize);
    formData.append('departamento', data.dept);
    formData.append('ciudad', data.city);
    formData.append('direccion', data.address?.trim() || '');
    formData.append('telefono', data.companyPhone?.trim() || '');
    formData.append('correo_contacto', (data.recruiterEmail || data.email)?.trim().toLowerCase() || '');
    formData.append('password', data.password || '');
    if (data.website) formData.append('sitio_web', data.website.trim());

    // Representante Legal y contacto
    formData.append('nombre_representante_legal', data.legalRepName?.trim() || '');
    formData.append('documento_representante_legal', data.legalRepDoc?.trim() || '');
    formData.append('persona_contacto', data.recruiterName?.trim() || '');

    // Archivos PDF para Supabase Storage
    if (files.camaraComercio) {
      formData.append('camara_comercio_pdf', files.camaraComercio);
    }
    if (files.rut) {
      formData.append('rut_pdf', files.rut);
    }
    if (files.cedulaRepLegal) {
      formData.append('cedula_rep_legal_pdf', files.cedulaRepLegal);
    }

    const response = await fetch(`${API_BASE_URL}/auth/registro-empresa-form`, {
      method: 'POST',
      body: formData,
    });

    if (!response.ok) {
      let msg = 'Error en el registro de empresa.';
      try {
        const errJson = await response.json();
        msg = extractErrorMessage(errJson, msg);
      } catch {
        // noop
      }
      const err = new Error(msg);
      err.status = response.status;
      throw err;
    }

    return await response.json();
  }

  /**
   * Registro de Institución Educativa (IES) con subida de PDFs de validez MEN a Supabase Storage
   * @param {Object} data Datos institucionales
   * @param {Object} files Archivos { resolucionMen, sniesCert, rut }
   */
  async registerInstitution(data, files = {}) {
    const formData = new FormData();

    formData.append('nombre_institucion', data.legalName?.trim() || '');
    if (data.acronym) formData.append('sigla', data.acronym.trim());
    formData.append('codigo_snies', data.sniesCode?.trim() || '');
    formData.append('caracter_academico', data.academicCharacter || 'Institución Universitaria');
    formData.append('origen_institucional', data.institutionOrigin);
    formData.append('nit', data.nit?.trim() || '');
    formData.append('departamento', data.dept);
    formData.append('ciudad', data.city);
    formData.append('direccion', data.address?.trim() || '');
    if (data.website) formData.append('sitio_web', data.website.trim());
    formData.append('correo_institucional', data.advisorEmail?.trim().toLowerCase() || '');
    formData.append('password', data.password || '');
    formData.append('telefono', data.phone?.trim() || 'No suministrado');
    formData.append('nombre_rector', data.rectorName?.trim() || '');
    formData.append('documento_rector', data.rectorDoc?.trim() || 'No suministrado');
    formData.append('nombre_contacto_asesor', data.advisorName?.trim() || '');
    formData.append('cargo_asesor', data.advisorRole?.trim() || '');

    // Documentos PDF
    if (files.resolucionMen) {
      formData.append('resolucion_men_pdf', files.resolucionMen);
    }
    if (files.sniesCert) {
      formData.append('snies_cert_pdf', files.sniesCert);
    }
    if (files.rut) {
      formData.append('rut_pdf', files.rut);
    }

    const response = await fetch(`${API_BASE_URL}/auth/registro-institucion-form`, {
      method: 'POST',
      body: formData,
    });

    if (!response.ok) {
      let msg = 'Error en el registro de institución educativa.';
      try {
        const errJson = await response.json();
        msg = extractErrorMessage(errJson, msg);
      } catch {
        // noop
      }
      const err = new Error(msg);
      err.status = response.status;
      throw err;
    }

    return await response.json();
  }

  /**
   * Registro y pre-registro de Egresado Universitario con soporte para subida real de Diploma PDF.
   * @param {Object} data Datos del egresado
   * @param {File|null} diplomaFile Archivo PDF del diploma o acta de grado seleccionado por el usuario
   */
  async getAcademicCatalog() {
    const response = await fetch(`${API_BASE_URL}/auth/catalogo-academico`);
    if (!response.ok) throw new Error('No se pudo cargar el catálogo académico. Intenta de nuevo.');
    return response.json();
  }

  async registerGraduate(data, diplomaFile = null) {
    let response;

    if (diplomaFile) {
      const formData = new FormData();
      formData.append('tipo_documento', data.docType || 'CC');
      formData.append('numero_documento', data.docNumber?.trim() || '');
      formData.append('nombre_completo', data.fullName?.trim() || '');
      formData.append('correo', data.email?.trim().toLowerCase() || '');
      formData.append('password', data.password || '');
      if (data.phone) formData.append('telefono', data.phone.trim());
      formData.append('departamento', data.dept);
      formData.append('ciudad', data.city);
      if (data.institutionId) formData.append('id_institucion', data.institutionId);
      formData.append('carrera', data.career?.trim() || '');
      formData.append('nivel_educativo', data.educationLevel);
        formData.append('ano_graduacion', String(data.graduationYear || ''));
      formData.append('autoriza_datos', String(data.habeasData ?? false));
      formData.append('diploma_pdf', diplomaFile);

      response = await fetch(`${API_BASE_URL}/auth/registro-egresado-form`, {
        method: 'POST',
        body: formData,
      });
    } else {
      const payload = {
        tipo_documento: data.docType || 'CC',
        numero_documento: data.docNumber?.trim() || '',
        nombre_completo: data.fullName?.trim() || '',
        correo: data.email?.trim().toLowerCase() || '',
        password: data.password || '',
        telefono: data.phone?.trim() || null,
        departamento: data.dept,
        ciudad: data.city,
        id_institucion: data.institutionId || null,
        carrera: data.career?.trim() || '',
        nivel_educativo: data.educationLevel,
          ano_graduacion: String(data.graduationYear || ''),
        autoriza_datos: data.habeasData ?? false,
      };

      response = await fetch(`${API_BASE_URL}/auth/registro-egresado`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload),
      });
    }

    if (!response.ok) {
      // Sin motivo legible (servidor despertando, corte del proxy): se dice el código y que se reintente
      let msg = `No pudimos completar el registro (error ${response.status}). Espera unos segundos e inténtalo de nuevo.`;
      try {
        const errJson = await response.json();
        msg = extractErrorMessage(errJson, msg);
      } catch {
        // la respuesta no era JSON: se queda el mensaje con el código
      }
      const err = new Error(msg);
      err.status = response.status;
      throw err;
    }

    return await response.json();
  }
}

export const authService = new AuthService();
export default authService;

