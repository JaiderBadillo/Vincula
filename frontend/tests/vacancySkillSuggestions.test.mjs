import assert from 'node:assert/strict';
import test from 'node:test';
import { suggestTechnicalSkills } from '../src/utils/vacancySkillSuggestions.js';

test('el cargo define sugerencias específicas aunque el área sea general', () => {
  const nurse = suggestTechnicalSkills('Enfermera jefe', 'Tecnología y datos');
  assert.equal(nurse.source, 'el cargo');
  assert.ok(nurse.suggestions.includes('Seguridad del paciente'));
  assert.ok(!nurse.suggestions.includes('React'));
  assert.ok(suggestTechnicalSkills('Contador público').suggestions.includes('Normas NIIF'));
  assert.ok(suggestTechnicalSkills('Desarrollador web').suggestions.includes('APIs REST'));
});

test('las carreras de la vacante amplían las sugerencias y "sistemas" suelto no la vuelve de software', () => {
  const r = suggestTechnicalSkills('Analista', 'Tecnología, sistemas y datos', ['Contaduría Pública', 'Ingeniería Industrial']);
  assert.equal(r.source, 'las carreras');
  assert.ok(r.suggestions.includes('Normas NIIF') && r.suggestions.includes('Lean manufacturing'));
  assert.ok(!r.suggestions.includes('React'));
  const mix = suggestTechnicalSkills('Desarrollador web', '', ['Tecnología en Diseño de Modas']);
  assert.equal(mix.source, 'el cargo y las carreras');
  assert.ok(mix.suggestions.includes('APIs REST') && mix.suggestions.includes('Patronaje'));
  assert.ok(mix.suggestions.length <= 12);
  assert.ok(!suggestTechnicalSkills('Coordinador de sistemas de gestión').suggestions.includes('React'));
});

test('el área orienta si el cargo no tiene especialidad y no se inventan requisitos sin contexto', () => {
  assert.ok(suggestTechnicalSkills('Analista', 'Logística y transporte').suggestions.includes('Control de inventarios'));
  assert.ok(suggestTechnicalSkills('Gestor', 'Calidad y mejora continua').suggestions.includes('Auditorías internas'));
  assert.deepEqual(suggestTechnicalSkills('Cargo por definir', ''), { suggestions: [], source: null });
});
