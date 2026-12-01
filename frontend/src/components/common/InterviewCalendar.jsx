import { useEffect, useMemo, useState } from 'react';
import { interviewService } from '../../services/interviewService.js';

const DAYS = ['Lun', 'Mar', 'Mié', 'Jue', 'Vie', 'Sáb', 'Dom'];
const STATUS = {
  programada: ['Pendiente de confirmar', 'bg-amber-50 text-amber-800 border-amber-200'],
  confirmada: ['Confirmada', 'bg-emerald-50 text-emerald-800 border-emerald-200'],
  reprogramada: ['Piden otra fecha', 'bg-amber-50 text-amber-800 border-amber-200'],
  cancelada: ['Cancelada', 'bg-rose-50 text-rose-700 border-rose-200'],
  realizada: ['Realizada', 'bg-page text-secondary border-line'],
};
const iso = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
const longDate = (value) => new Date(`${value}T12:00:00`).toLocaleDateString('es-CO', { weekday: 'long', day: 'numeric', month: 'long' });

/** Texto con los enlaces convertidos en vínculos que abren en otra pestaña. */
function Linked({ text }) {
  return text.split(/(https?:\/\/[^\s]+)/g).map((part, i) => (/^https?:\/\//.test(part)
    ? <a key={i} href={part} target="_blank" rel="noreferrer noopener" className="break-all font-semibold text-green-dark">{part}</a>
    : <span key={i}>{part}</span>));
}

function Detail({ item, viewer, onSaved }) {
  const [note, setNote] = useState(item.nota || '');
  const [state, setState] = useState({ busy: false, error: '', ok: '' });
  useEffect(() => { setNote(item.nota || ''); setState({ busy: false, error: '', ok: '' }); }, [item.id]); // eslint-disable-line react-hooks/exhaustive-deps
  const [label, tone] = STATUS[item.estado] || [item.estado, 'bg-page text-secondary border-line'];
  const other = viewer === 'egresado' ? 'la empresa' : 'el egresado';

  async function save() {
    setState({ busy: true, error: '', ok: '' });
    try {
      onSaved(await interviewService.saveNote(item.id, note));
      setState({ busy: false, error: '', ok: note.trim() ? `Nota guardada; ${other} también la ve.` : 'Nota borrada.' });
    } catch (err) {
      setState({ busy: false, error: err.message, ok: '' });
    }
  }

  return (
    <article className="rounded-2xl border border-line bg-white p-5 shadow-2xs">
      <div className="flex flex-wrap items-start justify-between gap-2">
        <div>
          <h3 className="m-0 font-display text-base font-bold text-ink">{item.vacante}</h3>
          <p className="m-0 text-xs text-secondary">{viewer === 'egresado' ? item.empresa : item.candidato} · {item.codigo_vacante}</p>
        </div>
        <span className={`rounded-full border px-2.5 py-0.5 text-[0.68rem] font-bold ${tone}`}>{label}</span>
      </div>
      <dl className="m-0 mt-4 grid gap-2 text-sm sm:grid-cols-2">
        <div><dt className="text-xs text-secondary">Fecha</dt><dd className="m-0 font-semibold first-letter:uppercase text-ink">{longDate(item.fecha)}</dd></div>
        <div><dt className="text-xs text-secondary">Hora (Colombia)</dt><dd className="m-0 font-semibold text-ink">{item.franja}</dd></div>
        <div><dt className="text-xs text-secondary">Modalidad</dt><dd className="m-0 font-semibold text-ink">{item.modalidad}</dd></div>
        {item.reclutador && <div><dt className="text-xs text-secondary">Entrevistador(a)</dt><dd className="m-0 font-semibold text-ink">{item.reclutador}</dd></div>}
        <div className="sm:col-span-2"><dt className="text-xs text-secondary">Objetivo</dt><dd className="m-0 text-ink">{item.objetivo}</dd></div>
      </dl>

      <div className="mt-4 rounded-xl bg-page/70 p-3.5 text-sm">
        {item.enlace ? (
          <div className="flex flex-wrap items-center gap-2">
            <a href={item.enlace} target="_blank" rel="noreferrer noopener" className="rounded-xl bg-green px-4 py-2 text-xs font-bold text-white no-underline hover:bg-green-dark">Unirme a la reunión</a>
            <span className="text-xs text-secondary">{item.enlace_vincula ? 'Sala creada por Vincula' : 'Enlace registrado por la empresa'}</span>
          </div>
        ) : item.lugar ? (
          <p className="m-0"><strong>Lugar:</strong> {item.lugar}</p>
        ) : (
          <p className="m-0 text-secondary">{item.modalidad === 'Virtual' ? 'Sin enlace todavía: agrégalo en la nota si lo tienen por otro medio.' : 'Lugar por confirmar.'}</p>
        )}
      </div>

      <div className="mt-4">
        <label htmlFor={`nota-${item.id}`} className="mb-1 block text-xs font-bold text-ink">Nota compartida</label>
        {item.nota && (
          <p className="m-0 mb-2 whitespace-pre-line rounded-xl border border-line px-3 py-2 text-sm text-ink">
            <Linked text={item.nota} />
            <span className="mt-1 block text-[0.68rem] text-secondary">Escrita por {item.nota_autor === viewer || (viewer !== 'egresado' && item.nota_autor === 'empresa') ? 'ti' : other}</span>
          </p>
        )}
        <textarea id={`nota-${item.id}`} rows={2} maxLength={1000} value={note} onChange={(e) => setNote(e.target.value)}
          placeholder="Ej. Enlace de Zoom o Teams, documentos para llevar, instrucciones de llegada"
          className="w-full rounded-xl border border-line px-3 py-2 text-sm text-ink outline-none focus:border-green" />
        <div className="mt-2 flex items-center gap-3">
          <button type="button" onClick={save} disabled={state.busy || note.trim() === (item.nota || '').trim()}
            className="cursor-pointer rounded-xl bg-ink px-4 py-2 text-xs font-bold text-white disabled:cursor-default disabled:opacity-50">
            {state.busy ? 'Guardando…' : 'Guardar nota'}
          </button>
          {state.ok && <span className="text-xs text-green-dark" role="status">{state.ok}</span>}
          {state.error && <span className="text-xs text-rose-700" role="alert">{state.error}</span>}
        </div>
      </div>
    </article>
  );
}

/** Calendario mensual de entrevistas. `viewer`: 'egresado' o 'empresa'. */
export default function InterviewCalendar({ viewer }) {
  const today = iso(new Date());
  const [month, setMonth] = useState(() => { const d = new Date(); return new Date(d.getFullYear(), d.getMonth(), 1); });
  const [items, setItems] = useState(null);
  const [error, setError] = useState('');
  const [selected, setSelected] = useState(today);

  const cells = useMemo(() => {
    const start = new Date(month);
    start.setDate(1 - ((month.getDay() + 6) % 7)); // la semana empieza el lunes
    return Array.from({ length: 42 }, (_, i) => { const d = new Date(start); d.setDate(start.getDate() + i); return d; });
  }, [month]);

  useEffect(() => {
    let alive = true;
    setItems(null);
    interviewService.list(iso(cells[0]), iso(cells[41]))
      .then((list) => { if (alive) { setItems(list); setError(''); } })
      .catch((err) => { if (alive) setError(err.message); });
    return () => { alive = false; };
  }, [cells]);

  const byDay = useMemo(() => (items || []).reduce((acc, it) => ({ ...acc, [it.fecha]: [...(acc[it.fecha] || []), it] }), {}), [items]);
  const ofDay = byDay[selected] || [];
  const upcoming = (items || []).filter((it) => it.fecha >= today && it.estado !== 'cancelada').slice(0, 5);
  const replace = (saved) => setItems((list) => list.map((it) => (it.id === saved.id ? saved : it)));
  const shift = (n) => setMonth((m) => new Date(m.getFullYear(), m.getMonth() + n, 1));

  return (
    <div className="grid gap-6 lg:grid-cols-[minmax(0,1.35fr)_minmax(0,1fr)]">
      <section className="rounded-2xl border border-line bg-white p-4 shadow-2xs sm:p-5" aria-label="Calendario de entrevistas">
        <div className="mb-3 flex items-center justify-between">
          <button type="button" onClick={() => shift(-1)} className="cursor-pointer rounded-lg px-2 py-1 text-lg text-ink hover:bg-page" aria-label="Mes anterior"><i className="bx bx-chevron-left" /></button>
          <h2 className="m-0 font-display text-base font-bold first-letter:uppercase text-ink">{month.toLocaleDateString('es-CO', { month: 'long', year: 'numeric' })}</h2>
          <button type="button" onClick={() => shift(1)} className="cursor-pointer rounded-lg px-2 py-1 text-lg text-ink hover:bg-page" aria-label="Mes siguiente"><i className="bx bx-chevron-right" /></button>
        </div>
        <div className="grid grid-cols-7 gap-1 text-center text-[0.68rem] font-bold uppercase text-secondary">
          {DAYS.map((d) => <span key={d}>{d}</span>)}
        </div>
        <div className="mt-1 grid grid-cols-7 gap-1">
          {cells.map((d) => {
            const key = iso(d);
            const list = byDay[key] || [];
            const outside = d.getMonth() !== month.getMonth();
            return (
              <button key={key} type="button" onClick={() => setSelected(key)} aria-label={`${longDate(key)}: ${list.length} entrevistas`}
                className={`min-h-16 cursor-pointer rounded-xl border p-1.5 text-left align-top transition-colors ${key === selected ? 'border-green bg-green/5' : 'border-line-soft hover:bg-page'} ${outside ? 'opacity-40' : ''}`}>
                <span className={`text-xs font-bold ${key === today ? 'rounded-full bg-green px-1.5 text-white' : 'text-ink'}`}>{d.getDate()}</span>
                {list.slice(0, 2).map((it) => (
                  <span key={it.id} className={`mt-1 block truncate rounded px-1 text-[0.62rem] font-semibold ${it.estado === 'cancelada' ? 'bg-rose-50 text-rose-700 line-through' : 'bg-lime/30 text-ink'}`}>
                    {it.franja.split(' - ')[0]} {viewer === 'egresado' ? it.empresa : it.candidato}
                  </span>
                ))}
                {list.length > 2 && <span className="mt-0.5 block text-[0.6rem] text-secondary">+{list.length - 2} más</span>}
              </button>
            );
          })}
        </div>
        {error && <p className="m-0 mt-3 text-sm text-rose-700" role="alert">{error}</p>}
        {!items && !error && <p className="m-0 mt-3 text-sm text-secondary" role="status">Cargando entrevistas…</p>}
      </section>

      <section className="space-y-4" aria-live="polite">
        <h2 className="m-0 font-display text-base font-bold first-letter:uppercase text-ink">{longDate(selected)}</h2>
        {ofDay.length === 0 && <p className="m-0 rounded-xl bg-page/70 px-4 py-4 text-sm text-secondary">No hay entrevistas este día.</p>}
        {ofDay.map((it) => <Detail key={it.id} item={it} viewer={viewer} onSaved={replace} />)}
        {upcoming.length > 0 && (
          <div>
            <h3 className="m-0 mb-2 text-xs font-bold uppercase tracking-wider text-secondary">Próximas</h3>
            <ul className="m-0 list-none space-y-1.5 p-0">
              {upcoming.map((it) => (
                <li key={it.id}>
                  <button type="button" onClick={() => setSelected(it.fecha)} className="w-full cursor-pointer rounded-xl border border-line bg-white px-3 py-2 text-left text-xs hover:bg-page">
                    <strong className="text-ink">{longDate(it.fecha)} · {it.franja.split(' - ')[0]}</strong>
                    <span className="block text-secondary">{it.vacante} · {viewer === 'egresado' ? it.empresa : it.candidato}</span>
                  </button>
                </li>
              ))}
            </ul>
          </div>
        )}
      </section>
    </div>
  );
}
