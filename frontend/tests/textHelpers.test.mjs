import assert from 'node:assert/strict';
import test from 'node:test';
import { formatApplicationDate, getInitials, plural } from '../src/utils/formatters.js';

test('el sustantivo concuerda con la cantidad', () => {
  assert.equal(plural(1, 'vacante'), '1 vacante');
  assert.equal(plural(0, 'vacante'), '0 vacantes');
  assert.equal(plural(2, 'postulación', 'postulaciones'), '2 postulaciones');
});

test('las iniciales no cuentan el tratamiento', () => {
  assert.equal(getInitials('Ing. Juan David Paredes'), 'JD');
  assert.equal(getInitials('Dra. Ana Ruiz'), 'AR');
  assert.equal(getInitials('  María   Ingrid  '), 'MI');
  assert.equal(getInitials(''), 'U');
  assert.equal(getInitials(undefined, 'EG'), 'EG');
});

test('la fecha acepta un día o un instante con hora, y una ilegible no rompe la vista', () => {
  assert.equal(formatApplicationDate('2026-11-30'), '30 nov 2026');
  assert.equal(formatApplicationDate('2026-11-30T14:05:00+00:00'), '30 nov 2026');
  // 02:00 UTC del 1 de diciembre todavía es 30 de noviembre en Colombia
  assert.equal(formatApplicationDate('2026-12-01T02:00:00+00:00'), '30 nov 2026');
  assert.equal(formatApplicationDate('no-es-fecha'), '—');
  assert.equal(formatApplicationDate(null), '—');
});
