import { Link } from 'react-router-dom';
import LoadingDots from '../common/LoadingDots.jsx';
import VacancyCard from './VacancyCard.jsx';

export const HIGH_MATCH = 70; // % de afinidad desde el que una vacante cuenta como alto match

/** jobs: null mientras carga, undefined si falló, o la lista ya filtrada y ordenada por afinidad. */
export default function HighMatchVacanciesSection({ jobs, onOpenJob, onApplyJob, appliedJobIds = new Set(), isSaved, toggleSave }) {
  return (
    <section id="oportunidades" aria-labelledby="high-match-title" className="space-y-4 scroll-mt-24">
      <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-3 border-b border-line pb-4">
        <div>
          <div className="flex items-center gap-2.5">
            <h2 id="high-match-title" className="m-0 font-display text-lg sm:text-xl font-bold tracking-tight text-ink">
              Vacantes con alto match
            </h2>
            <span className="rounded-full bg-ink px-2.5 py-0.5 text-xs font-bold text-lime">
              {jobs === null ? <LoadingDots /> : jobs === undefined ? 'No disponible' : jobs.length}
            </span>
          </div>
          <p className="m-0 mt-1 text-xs sm:text-sm text-body-muted">
            Vacantes con {HIGH_MATCH}% o más de afinidad con tu carrera, habilidades y experiencia.
          </p>
        </div>
        <Link
          to="/dashboard/vacantes"
          className="inline-flex items-center gap-1.5 text-xs font-bold text-green-dark hover:text-green hover:underline no-underline self-start sm:self-auto shrink-0"
        >
          <span>Ver todas las vacantes</span>
          <i className="bx bx-right-arrow-alt text-base" />
        </Link>
      </div>

      {jobs === null ? (
        <p className="m-0 rounded-2xl border border-line bg-white p-6 text-center text-sm text-secondary">Calculando tu afinidad <LoadingDots /></p>
      ) : jobs === undefined ? (
        <p className="m-0 rounded-2xl border border-line bg-white p-6 text-center text-sm text-secondary">No pudimos calcular tu afinidad ahora. Intenta de nuevo más tarde.</p>
      ) : jobs.length ? (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {jobs.map((job) => (
            <VacancyCard
              key={job.id}
              job={job}
              tone="dark"
              isApplied={appliedJobIds.has(job.id)}
              onOpen={onOpenJob}
              onApply={onApplyJob}
              bookmark={{
                active: isSaved(job.id),
                onToggle: () => toggleSave(job.id),
                title: isSaved(job.id) ? 'Quitar de vacantes guardadas' : 'Guardar vacante',
              }}
            />
          ))}
        </div>
      ) : (
        <div className="rounded-2xl border border-line bg-white p-8 text-center shadow-2xs">
          <p className="m-0 font-display text-base font-bold text-ink">Aún no hay vacantes con {HIGH_MATCH}% o más de afinidad</p>
          <p className="m-0 mt-1 text-xs text-body-muted">Completa tus habilidades y experiencia en el perfil, o revisa todas las vacantes.</p>
        </div>
      )}
    </section>
  );
}
