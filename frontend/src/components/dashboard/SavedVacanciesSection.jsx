import { Link } from 'react-router-dom';
import LoadingDots from '../common/LoadingDots.jsx';
import { useSavedJobs } from '../../hooks/useSavedJobs.js';
import VacancyCard from './VacancyCard.jsx';

export default function SavedVacanciesSection({ onOpenJob, onApplyJob, appliedJobIds = new Set() }) {
  const { savedJobs, savedCount, savedLoaded, removeSaved } = useSavedJobs();

  return (
    <section
      id="vacantes-guardadas"
      aria-labelledby="saved-vacancies-title"
      className="space-y-4 scroll-mt-24 transition-all duration-300"
    >
      {/* ─── Encabezado de la Sección ─── */}
      <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-3 border-b border-line pb-4">
        <div>
          <div className="flex items-center gap-2.5">
            <h2
              id="saved-vacancies-title"
              className="m-0 font-display text-lg sm:text-xl font-bold tracking-tight text-ink"
            >
              Vacantes Guardadas
            </h2>
            <span className="rounded-full bg-lime/25 px-2.5 py-0.5 text-xs font-bold text-green-dark border border-lime/50">
              {savedLoaded ? `${savedCount} ${savedCount === 1 ? 'favorita' : 'favoritas'}` : <LoadingDots />}
            </span>
          </div>
          <p className="m-0 mt-1 text-xs sm:text-sm text-body-muted">
            Oportunidades que has guardado para revisar y preparar tu postulación. Se guardan en tu cuenta.
          </p>
        </div>

        <Link
          to="/dashboard/vacantes"
          className="inline-flex items-center gap-1.5 text-xs font-bold text-green-dark hover:text-green hover:underline no-underline self-start sm:self-auto shrink-0"
        >
          <span>Explorar catálogo completo</span>
          <i className="bx bx-right-arrow-alt text-base" />
        </Link>
      </div>

      {/* ─── Grid de Tarjetas de Vacantes Guardadas ─── */}
      {!savedLoaded ? (
        <p className="m-0 rounded-2xl border border-line bg-white p-6 text-center text-sm text-secondary">Cargando tus vacantes guardadas <LoadingDots /></p>
      ) : savedJobs.length > 0 ? (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {savedJobs.map((job) => (
            <VacancyCard
              key={job.id}
              job={job}
              isApplied={appliedJobIds.has(job.id)}
              onOpen={onOpenJob}
              onApply={onApplyJob}
              bookmark={{ active: true, onToggle: () => removeSaved(job.id), title: 'Quitar de vacantes guardadas' }}
            />
          ))}
        </div>
      ) : (
        /* ─── Estado Vacío (Empty State) ─── */
        <div className="rounded-2xl border border-line bg-white p-8 sm:p-10 text-center shadow-2xs space-y-3">
          <span className="grid size-12 place-items-center rounded-2xl bg-amber-50 text-amber-600 border border-amber-200 mx-auto">
            <i className="bx bx-bookmark-alt text-2xl" />
          </span>
          <div>
            <h3 className="m-0 font-display text-base font-bold text-ink">
              No tienes vacantes guardadas todavía
            </h3>
            <p className="m-0 mt-1 text-xs text-body-muted max-w-md mx-auto leading-relaxed">
              Cuando encuentres ofertas interesantes en el portal de vacantes, haz clic en el icono de marcador para guardarlas aquí y revisarlas con calma.
            </p>
          </div>
          <div className="pt-2">
            <Link
              to="/dashboard/vacantes"
              className="inline-flex items-center gap-2 rounded-xl bg-ink px-4 py-2.5 text-xs font-bold text-white shadow-xs hover:bg-ink-soft transition-colors no-underline"
            >
              <i className="bx bx-search text-base text-lime" />
              <span>Explorar Vacantes Activas</span>
            </Link>
          </div>
        </div>
      )}
    </section>
  );
}
