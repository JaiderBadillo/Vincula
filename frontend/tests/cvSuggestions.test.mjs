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
