import assert from 'node:assert/strict';
import { daysUntil, formatClosingLabel } from '../src/utils/formatters.js';

const label = (date) => formatClosingLabel(daysUntil(date, '2026-11-29'));

assert.equal(label('2026-11-30'), 'Cierra en 1 día');
assert.equal(label('2026-11-29'), 'Cierra hoy'); // el día del cierre
assert.equal(label('2026-11-28'), 'Convocatoria cerrada'); // al día siguiente ya cerró
assert.equal(daysUntil('2027-01-01', '2026-12-31'), 1);
assert.equal(daysUntil(''), null);
assert.equal(daysUntil('no es fecha'), null);

console.log('closingDate: ok');
