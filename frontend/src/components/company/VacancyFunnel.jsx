import { useEffect, useState } from 'react';
import { vacancyService } from '../../services/vacancyService.js';

const STAGES = [
  ['alcance', 'Egresados que la vieron'],
  ['postulaciones', 'Postulaciones'],
  ['preseleccionadas', 'Preselección'],
  ['entrevistas', 'Entrevista'],
  ['contratadas', 'Contratados'],
];
const STATUS = { abierta: 'Abierta', pausada: 'Pausada', cerrada: 'Cerrada', inhabilitada: 'Inhabilitada' };

/** Embudo por vacante (RF-019): alcance, visitas y conversión calculados con los registros de cada oferta. */
export default function VacancyFunnel() {
  const [state, setState] = useState({ rows: null, error: '' });

  useEffect(() => {
    let active = true;
    vacancyService
      .getVacancyFunnel()
      .then((rows) => active && setState({ rows, error: '' }))
      .catch((err) => active && setState({ rows: null, error: err.message }));
    return () => {
      active = false;
    };
  }, []);

  const { rows, error } = state;

  return (
    <section className="rounded-2xl border border-line bg-white p-5 sm:p-6" aria-labelledby="funnel-title">
      <h2 id="funnel-title" className="m-0 font-display text-lg font-bold text-ink">Embudo por vacante</h2>
      <p className="m-0 mt-1 text-xs text-secondary">
        Una visita es abrir la ficha. Se cuentan desde que se activó esta medición y nunca se muestra quién la vio.
      </p>
      {error && <p className="m-0 mt-3 text-sm text-rose-700" role="alert">{error}</p>}
      {!rows && !error && <p className="m-0 mt-3 text-sm text-secondary" role="status">Calculando…</p>}
      {rows?.length === 0 && <p className="m-0 mt-3 text-sm text-secondary">Aún no tienes vacantes publicadas.</p>}
      {rows?.length > 0 && (
        <ul className="m-0 mt-4 grid max-h-[32rem] list-none gap-3 overflow-y-auto p-0 md:grid-cols-2">
          {rows.map((row) => {
            const top = Math.max(1, ...STAGES.map(([key]) => row[key]));
            return (
              <li key={row.id} className="rounded-xl border border-line p-4">
                <p className="m-0 text-sm font-bold text-ink">{row.titulo}</p>
                <p className="m-0 mt-0.5 text-xs text-secondary">
                  {STATUS[row.estado] || row.estado} · {row.visitas} {row.visitas === 1 ? 'visita' : 'visitas'}
                </p>
                <dl className="m-0 mt-3 grid gap-1.5">
                  {STAGES.map(([key, label]) => (
                    <div key={key} className="grid grid-cols-[9.5rem_1fr_2rem] items-center gap-2 text-xs">
                      <dt className="text-secondary">{label}</dt>
                      <dd className="m-0 h-2 overflow-hidden rounded-full bg-panel" aria-hidden="true">
                        <span className="block h-full rounded-full bg-green" style={{ width: `${(row[key] / top) * 100}%` }} />
                      </dd>
                      <dd className="m-0 text-right font-bold text-ink">{row[key]}</dd>
                    </div>
                  ))}
                </dl>
                <p className="m-0 mt-3 text-xs text-secondary">
                  {row.conversion == null
                    ? 'Sin visitas registradas todavía.'
                    : <>De quienes la vieron, <strong className="text-ink">{row.conversion}%</strong> se postuló.</>}
                </p>
              </li>
            );
          })}
        </ul>
      )}
    </section>
  );
}
