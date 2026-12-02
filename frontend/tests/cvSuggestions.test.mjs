import assert from 'node:assert/strict';
import test from 'node:test';
import { applySuggestions, buildSuggestions } from '../src/utils/cvSuggestions.js';

const analysis = {
  tecnicas: [{ nombre: 'Python', evidencia: 'x' }, { nombre: 'Excel', evidencia: 'y' }],
  blandas: [],
  idiomas: [{ nombre: 'Inglés', nivel: 'B2' }],
  enlaces: { github: 'github.com/ana' },
};

test('solo sugiere lo que no está en el perfil y respeta el máximo de habilidades', () => {
  const profile = { skills: [{ name: 'python' }], languages: [], links: { github: '' } };
  const items = buildSuggestions(analysis, profile);
  assert.deepEqual(items.map((i) => i.id), ['tech:Excel', 'lang:Inglés', 'link:github']);
  const next = applySuggestions(profile, items, 1);
  assert.deepEqual(next.skills.at(-1), { id: 's-1-0', name: 'Excel', level: 1, type: 'tech' });
  assert.equal(next.links.github, 'github.com/ana');
  const full = { skills: Array.from({ length: 20 }, (_, i) => ({ name: `h${i}` })) };
  assert.equal(applySuggestions(full, items, 1).skills.length, 20);
});

test('propone la experiencia leída y la guarda en la trayectoria con el formato del formulario', () => {
  const job = { cargo: 'Auxiliar de bodega', empresa: 'Distribuidora Andina', inicio: '2023-02', fin: null, actual: true, aproximada: false, descripcion: 'Control de inventarios.' };
  const old = { cargo: 'Cajero', empresa: 'Tienda Sur', inicio: '2021-01', fin: '2021-12', actual: false, aproximada: true };
  const profile = { skills: [], experience: [{ role: 'Cajero', company: 'Tienda Sur' }] };
  const items = buildSuggestions({ experiencia: [job, old, { cargo: 'Sin fechas', inicio: null }] }, profile);
  assert.deepEqual(items.map((i) => i.label), ['Auxiliar de bodega · Distribuidora Andina']); // la repetida y la sin fechas no
  assert.match(items[0].detail, /feb 2023 – actualidad/);
  const next = applySuggestions(profile, items, 7);
  assert.deepEqual(next.experience.at(-1), {
    id: 'e-7-0', type: 'work', role: 'Auxiliar de bodega', company: 'Distribuidora Andina',
    start: '2023-02', end: '', current: true, description: 'Control de inventarios.',
  });
  const approx = buildSuggestions({ experiencia: [{ ...old, cargo: 'Mesero' }] }, { experience: [] });
  assert.match(approx[0].detail, /solo dice el año/);
});
