// Mensajes concretos cuando la respuesta no trae un motivo del servidor (corte de red, proxy de Vercel,
// servidor despertando). El servidor ya responde siempre JSON con «detail»; esto cubre lo que no llega a él.

const BY_STATUS = {
  400: 'Algún dato enviado no es válido. Revisa el formulario.',
  401: 'Tu sesión venció o no es válida. Inicia sesión de nuevo.',
  403: 'No tienes permiso para hacer esta acción.',
  404: 'No encontramos lo que buscas: puede que se haya eliminado o que el enlace no sea correcto.',
  408: 'El servidor tardó demasiado en responder. Espera unos segundos e inténtalo de nuevo.',
  409: 'Esos datos chocan con información que ya existe.',
  413: 'El archivo es demasiado grande para subirlo.',
  422: 'Algún dato no tiene el formato esperado. Revisa los campos marcados.',
  429: 'Hiciste demasiados intentos seguidos. Espera un momento antes de volver a intentarlo.',
  500: 'Ocurrió un error inesperado en el servidor. Inténtalo de nuevo en unos segundos.',
  502: 'El servidor no está disponible en este momento (puede estar despertando). Inténtalo de nuevo en unos segundos.',
  503: 'El servidor no está disponible en este momento (puede estar despertando). Inténtalo de nuevo en unos segundos.',
  504: 'El servidor tardó demasiado en responder (puede estar despertando). Espera unos segundos e inténtalo de nuevo.',
};

export const NETWORK_ERROR = 'No pudimos conectar con el servidor. Revisa tu conexión a internet e inténtalo de nuevo.';

export function statusMessage(status) {
  return BY_STATUS[status] || `La solicitud no se pudo completar (error ${status}). Inténtalo de nuevo.`;
}

/**
 * Se instala una vez al arrancar. Toda petición de la app pasa por aquí:
 * - sin conexión, el error dice eso en lugar de «Failed to fetch»;
 * - una respuesta de error que no es JSON (página del proxy) se convierte en JSON con el motivo del código,
 *   así los 100 lugares que leen «detail» muestran un mensaje concreto sin cambiar cada uno.
 */
export function installHttpErrorMessages(target = window) {
  const original = target.fetch.bind(target);
  target.fetch = async (...args) => {
    let response;
    try {
      response = await original(...args);
    } catch (err) {
      if (err?.name === 'AbortError') throw err;
      throw new TypeError(NETWORK_ERROR);
    }
    if (response.ok || (response.headers.get('content-type') || '').includes('json')) return response;
    return new Response(JSON.stringify({ detail: statusMessage(response.status) }), {
      status: response.status,
      statusText: response.statusText,
      headers: { 'content-type': 'application/json' },
    });
  };
}
