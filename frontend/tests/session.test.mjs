import assert from 'node:assert/strict';
import test from 'node:test';
import { createSessionFetch, expiresSoon } from '../src/services/session.js';

const jwt = (seconds, id) => `x.${Buffer.from(JSON.stringify({ exp: Math.floor(Date.now() / 1000) + seconds, id })).toString('base64url')}.y`;
const reply = (status, body = {}) => ({ status, ok: status < 400, json: async () => body });

function harness({ token, refresh = () => reply(200, { access_token: jwt(900, 'nuevo') }), api = () => reply(200) }) {
  const state = { token, calls: [], expired: 0 };
  const sessionFetch = createSessionFetch({
    apiBase: '/api/v1',
    origin: 'https://vincula.test',
    getToken: () => state.token,
    saveSession: (data) => { state.token = data.access_token; },
    onExpired: () => { state.expired += 1; state.token = null; },
    fetchImpl: async (url, init) => {
      const path = new URL(url, 'https://vincula.test').pathname;
      state.calls.push({ path, auth: new Headers(init?.headers || {}).get('authorization'), credentials: init?.credentials });
      return path.endsWith('/auth/refresh') ? refresh() : api(state);
    },
  });
  const call = () => sessionFetch('/api/v1/cosas', { headers: { Authorization: `Bearer ${state.token}` } });
  return { state, call, sessionFetch };
}

const refreshes = (state) => state.calls.filter((c) => c.path.endsWith('/auth/refresh')).length;

test('detecta un token a punto de vencer', () => {
  assert.equal(expiresSoon(jwt(900)), false);
  assert.equal(expiresSoon(jwt(10)), true);
});

test('renueva antes de pedir y una sola vez para peticiones simultáneas', async () => {
  const { state, call } = harness({ token: jwt(5, 'viejo') });
  await Promise.all([call(), call(), call()]);
  assert.equal(refreshes(state), 1);
  assert.ok(state.calls.filter((c) => c.path === '/api/v1/cosas').every((c) => c.auth === `Bearer ${state.token}`));
});

test('tras un 401 renueva y reintenta', async () => {
  let first = true;
  const { state, call } = harness({ token: jwt(900, 'viejo'), api: () => { const r = reply(first ? 401 : 200); first = false; return r; } });
  assert.equal((await call()).status, 200);
  assert.equal(refreshes(state), 1);
});

test('si la renovación se rechaza, cierra la sesión', async () => {
  const { state, call } = harness({ token: jwt(900, 'viejo'), refresh: () => reply(401), api: () => reply(401) });
  assert.equal((await call()).status, 401);
  assert.equal(state.expired, 1);
});

test('el inicio de sesión envía y recibe la cookie, sin reintentos', async () => {
  const { state, sessionFetch } = harness({ token: null, api: () => reply(401) });
  await sessionFetch('/api/v1/auth/login', { method: 'POST' });
  assert.deepEqual([state.calls.length, state.calls[0].credentials], [1, 'include']);
});
