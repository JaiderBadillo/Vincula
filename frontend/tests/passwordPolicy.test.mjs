import assert from 'node:assert/strict';
import test from 'node:test';
import { passwordProblem } from '../src/utils/passwordPolicy.js';

test('exige 8 a 72 caracteres con letra, número y símbolo', () => {
  assert.equal(passwordProblem('Vincula-2026'), '');
  assert.equal(passwordProblem('Ñandú#9x'), '');
  assert.match(passwordProblem('Ab1*'), /al menos 8/);
  assert.match(passwordProblem('12345678*'), /letra/);
  assert.match(passwordProblem('Contraseña*'), /número/);
  assert.match(passwordProblem('Contrasena123'), /símbolo/);
  assert.match(passwordProblem('A1*' + 'x'.repeat(70)), /72/);
});
