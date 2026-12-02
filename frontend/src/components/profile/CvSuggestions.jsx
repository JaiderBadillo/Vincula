import { useEffect, useState } from 'react';
import { graduateProfileService } from '../../services/graduateProfileService.js';
import { MAX_SKILLS, applySuggestions, buildSuggestions } from '../../utils/cvSuggestions.js';

/** Muestra lo reconocido en la hoja recién subida. Nada entra al perfil sin que el egresado lo confirme. */
export default function CvSuggestions({ file, profile, updateProfile, disabled = false }) {
  const [state, setState] = useState({ analysis: null, error: '' });
  const [skipped, setSkipped] = useState([]);
  const [added, setAdded] = useState(0);

  useEffect(() => {
    let active = true;
    setState({ analysis: null, error: '' });
    setSkipped([]);
    setAdded(0);
    if (!file) return undefined;
    graduateProfileService
      .analyzeCv(file)
      .then((analysis) => active && setState({ analysis, error: '' }))
      .catch((error) => active && setState({ analysis: null, error: error.message }));
    return () => {
      active = false;
    };
  }, [file]);

  if (!file) return null;

  const items = state.analysis ? buildSuggestions(state.analysis, profile) : [];
  const chosen = items.filter((item) => !skipped.includes(item.id));
  const room = MAX_SKILLS - (profile.skills?.length || 0);
  const overLimit = chosen.filter((item) => item.kind === 'skill').length > room;

  function add() {
    updateProfile((current) => applySuggestions(current, chosen));
    setAdded(chosen.length);
  }

  return (
    <div className="rounded-xl border border-line bg-white p-4 text-left text-ink" aria-live="polite">
      <p className="m-0 font-display text-sm font-bold">Reconocido en {file.name}</p>
      {state.error && <p className="m-0 mt-2 text-xs text-rose-700" role="alert">{state.error}</p>}
      {!state.error && !state.analysis && <p className="m-0 mt-2 text-xs text-body-muted">Leyendo tu hoja de vida…</p>}
      {added > 0 && <p className="m-0 mt-2 text-xs text-green-dark">Agregado a tu perfil. Revisa el nivel en Habilidades.</p>}
      {state.analysis && !items.length && !added && (
        <p className="m-0 mt-2 text-xs text-body-muted">No encontramos competencias ni datos nuevos para tu perfil.</p>
      )}
      {items.length > 0 && (
        <>
          <p className="m-0 mt-1 text-xs text-body-muted">
            Marca lo que sea cierto. Las habilidades se agregan en nivel básico y la experiencia va a tu Trayectoria, donde puedes editarla. Los estudios no se leen.
          </p>
          <ul className="m-0 mt-3 grid max-h-56 list-none gap-1.5 overflow-y-auto p-0">
            {items.map((item) => (
              <li key={item.id}>
                <label className="flex cursor-pointer items-start gap-2 text-xs">
                  <input
                    type="checkbox"
                    className="mt-0.5 accent-green"
                    checked={!skipped.includes(item.id)}
                    onChange={() => setSkipped((s) => (s.includes(item.id) ? s.filter((x) => x !== item.id) : [...s, item.id]))}
                  />
                  <span>
                    <strong>{item.label}</strong>
                    <span className="block text-body-muted">{item.detail}</span>
                  </span>
                </label>
              </li>
            ))}
          </ul>
          {overLimit && <p className="m-0 mt-2 text-xs text-amber-800">Tu perfil admite {MAX_SKILLS} habilidades: desmarca algunas.</p>}
          <button
            type="button"
            onClick={add}
            disabled={disabled || !chosen.length || overLimit}
            className="mt-3 cursor-pointer rounded-xl bg-green px-4 py-2 text-xs font-bold text-white hover:bg-green-dark disabled:cursor-default disabled:opacity-50"
          >
            Agregar a mi perfil ({chosen.length})
          </button>
        </>
      )}
    </div>
  );
}
