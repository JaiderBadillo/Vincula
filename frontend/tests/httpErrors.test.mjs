import assert from 'node:assert/strict';
import test from 'node:test';
import { NETWORK_ERROR, installHttpErrorMessages, statusMessage } from '../src/utils/httpErrors.js';

function fakeWindow(impl) { return { fetch: impl }; }

test('una página de error del proxy se vuelve un motivo según el código', async () => {
  const w = fakeWindow(async () => new Response('<html>Gateway Timeout</html>', { status: 504, headers: { 'content-type': 'text/html' } }));
  installHttpErrorMessages(w);
  const r = await w.fetch('/api/v1/x');
  assert.equal(r.status, 504);
  assert.equal((await r.json()).detail, statusMessage(504));
});

test('el motivo del servidor (JSON) y las respuestas buenas pasan intactos', async () => {
  const w = fakeWindow(async (url) => (url === '/ok'
    ? new Response('pdf', { status: 200, headers: { 'content-type': 'application/pdf' } })
    : new Response(JSON.stringify({ detail: 'Ese correo ya está registrado.' }), { status: 409, headers: { 'content-type': 'application/json' } })));
  installHttpErrorMessages(w);
  assert.equal((await (await w.fetch('/x')).json()).detail, 'Ese correo ya está registrado.');
  assert.equal(await (await w.fetch('/ok')).text(), 'pdf');
});

test('sin conexión dice eso en lugar de «Failed to fetch»', async () => {
  const w = fakeWindow(async () => { throw new TypeError('Failed to fetch'); });
  installHttpErrorMessages(w);
  await assert.rejects(() => w.fetch('/x'), { message: NETWORK_ERROR });
});

test('un código sin mensaje propio lo menciona', () => {
  assert.match(statusMessage(418), /error 418/);
});
