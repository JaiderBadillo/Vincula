// Estándar único de contraseña (el mismo del servidor, backend/app/core/password_policy.py):
// de 8 a 72 caracteres, con al menos una letra, un número y un símbolo. Solo al crear o cambiar una.
export const PASSWORD_HINT = 'De 8 a 72 caracteres, con al menos una letra, un número y un símbolo.';

/** Qué le falta a la contraseña, o '' si cumple. */
export function passwordProblem(value = '') {
  if (value.length < 8) return 'La contraseña debe tener al menos 8 caracteres.';
  if (new TextEncoder().encode(value).length > 72) return 'La contraseña no puede superar 72 caracteres.';
  if (!/\p{L}/u.test(value)) return 'La contraseña debe incluir al menos una letra.';
  if (!/\d/.test(value)) return 'La contraseña debe incluir al menos un número.';
  if (!/[^\p{L}\p{N}\s]/u.test(value)) return 'La contraseña debe incluir al menos un símbolo (por ejemplo ! # $ % * ? _).';
  return '';
}
