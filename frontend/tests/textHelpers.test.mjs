import assert from 'node:assert/strict';
import test from 'node:test';
import { getInitials, plural } from '../src/utils/formatters.js';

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
