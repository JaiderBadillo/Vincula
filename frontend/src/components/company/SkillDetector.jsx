import { useState } from 'react';
import { aiService } from '../../services/aiService.js';

/** Habilidades reconocidas en el texto de la vacante (RF-027). Se sugieren; la persona decide cuáles agregar. */
export default function SkillDetector({ text, selected, onTechnical, onSoft }) {
  const [state, setState] = useState({ busy: false, found: null, error: '' });
  const taken = new Set(selected.map((s) => s.toLowerCase()));

  async function detect() {
    setState({ busy: true, found: null, error: '' });
    try {
      setState({ busy: false, found: await aiService.extractSkills(text.slice(0, 20000)), error: '' });
    } catch (err) {
      setState({ busy: false, found: null, error: err.message });
    }
  }

  const chips = (items, add, label) => items.filter((s) => !taken.has(s.nombre.toLowerCase())).map((s) => (
    <button key={`${label}-${s.nombre}`} type="button" onClick={() => add(s.nombre)} title={`En el texto: «${s.evidencia}»`}
      className="rounded-full border border-sand-line bg-white px-3 py-1 text-xs font-semibold text-ink hover:bg-sand cursor-pointer">
      + {s.nombre} <span className="font-normal text-secondary">({label})</span>
    </button>
  ));
  const total = state.found ? state.found.tecnicas.length + state.found.blandas.length : 0;

  return (
    <div className="space-y-2">
      <button type="button" onClick={detect} disabled={state.busy || text.trim().length < 3}
        className="rounded-xl border border-sand-line bg-cream px-3 py-1.5 text-xs font-bold text-ink hover:bg-sand cursor-pointer disabled:opacity-50">
        {state.busy ? 'Analizando…' : 'Detectar habilidades en el texto de la vacante'}
      </button>
      {state.error && <p role="alert" className="m-0 text-xs font-semibold text-rose-700">{state.error}</p>}
      {state.found && total === 0 && <p className="m-0 text-xs text-secondary">No se reconoció ninguna habilidad del vocabulario en el texto.</p>}
      {total > 0 && (
        <div className="flex flex-wrap gap-1.5">
          {chips(state.found.tecnicas, onTechnical, 'técnica')}
          {chips(state.found.blandas, onSoft, 'blanda')}
        </div>
      )}
    </div>
  );
}
