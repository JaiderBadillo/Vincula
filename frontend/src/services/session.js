/**
 * Renovación de sesión (RF-002, RNF-004). El token de acceso dura 900 s; el de refresco viaja solo en una
 * cookie HttpOnly que este código no puede leer. Se envuelve `fetch` una vez para no tocar cada servicio:
 * renueva antes de que venza (o tras un 401) y reintenta la petición.
 */

const SESSION_PATHS = ['/auth/login', '/auth/google', '/auth/refresh', '/auth/logout'];
const MARGIN_SECONDS = 30;

export function expiresSoon(token, now = Date.now()) {
  try {
    const { exp } = JSON.parse(atob(token.split('.')[1].replace(/-/g, '+').replace(/_/g, '/')));
    return exp * 1000 - now < MARGIN_SECONDS * 1000;
  } catch {
    return false; // token no legible: que decida el servidor
  }
}

export function createSessionFetch({ apiBase, fetchImpl, getToken, saveSession, onExpired, locks, origin }) {
  const base = new URL(apiBase, origin).href.replace(/\/$/, '');
  let pending = null;

  async function renewNow(stale) {
    const current = getToken();
    if (current && current !== stale && !expiresSoon(current)) return current; // lo renovó otra pestaña
    const res = await fetchImpl(`${base}/auth/refresh`, { method: 'POST', credentials: 'include' });
    if (res.status === 401) {
      onExpired();
      return null;
    }
    if (!res.ok) return null; // fallo temporal: se conserva la sesión
    const data = await res.json();
    saveSession(data);
    return data.access_token;
  }

  // El token de refresco es de un solo uso: una sola renovación a la vez, también entre pestañas.
  function renew(stale) {
    pending ??= (locks ? locks.request('vincula.refresh', () => renewNow(stale)) : renewNow(stale))
      .catch(() => null)
      .finally(() => { pending = null; });
    return pending;
  }

  return async function sessionFetch(input, init = {}) {
    const url = typeof input === 'string' || input instanceof URL ? new URL(input, origin).href : null;
    if (!url || !url.startsWith(`${base}/`)) return fetchImpl(input, init);
    const path = url.slice(base.length).split('?')[0];
    if (SESSION_PATHS.includes(path)) return fetchImpl(input, { ...init, credentials: 'include' });

    const headers = new Headers(init.headers || {});
    if (!headers.get('authorization')?.startsWith('Bearer ')) return fetchImpl(input, init);
    const send = (token) => {
      if (token) headers.set('authorization', `Bearer ${token}`);
      return fetchImpl(input, { ...init, headers });
    };

    let token = getToken();
    if (token && expiresSoon(token)) token = (await renew(token)) || token;
    const response = await send(token);
    if (response.status !== 401 || !token) return response;
    const renewed = await renew(token);
    return renewed && renewed !== token ? send(renewed) : response;
  };
}
