import GraduatePageHero from '../components/dashboard/GraduatePageHero.jsx';
import LoadingDots from '../components/common/LoadingDots.jsx';
import { graduatePhotos } from '../data/graduateImages.js';
import { useEffect, useMemo, useState } from 'react';
import { applicationService } from '../services/applicationService.js';
import { aiService } from '../services/aiService.js';
import DashboardStatCard from '../components/dashboard/DashboardStatCard.jsx';
import GraduatePortalLayout from '../components/dashboard/GraduatePortalLayout.jsx';
import GridVacancyDetailModal from '../components/dashboard/GridVacancyDetailModal.jsx';
import ResumeUploadCard from '../components/dashboard/ResumeUploadCard.jsx';
import SavedVacanciesSection from '../components/dashboard/SavedVacanciesSection.jsx';
import HighMatchVacanciesSection, { HIGH_MATCH } from '../components/dashboard/HighMatchVacanciesSection.jsx';
import { mapVacancyDetail } from '../utils/vacancyDetail.js';
import { useSavedJobs } from '../hooks/useSavedJobs.js';
import { useProfile, computeProfileStrength } from '../hooks/useProfile.js';
import { authService } from '../services/authService.js';

export default function GraduateDashboard() {
  const { savedJobs, savedCount, savedLoaded, isSaved, toggleSave } = useSavedJobs();
  const { profile, loading: profileLoading } = useProfile();
  const currentUser = authService.getCurrentUser();
  const rawName = profile?.fullName || currentUser?.nombre || '';
  const firstName = rawName.trim().split(' ')[0] || 'Egresado';
  const { score: profileScore } = useMemo(() => computeProfileStrength(profile), [profile]);

  const [detailJob, setDetailJob] = useState(null);
  const [appliedJobs, setAppliedJobs] = useState(new Set());
  const [toastMessage, setToastMessage] = useState(null);
  const [highMatchJobs, setHighMatchJobs] = useState(null); // null: cargando · undefined: falló

  useEffect(() => {
    let active = true;
    aiService.getRecommendedVacancies(50)
      .then((res) => active && setHighMatchJobs((res?.vacantes || [])
        .filter((v) => v.match_score >= HIGH_MATCH)
        .sort((a, b) => b.match_score - a.match_score)
        .map(mapVacancyDetail)))
      .catch(() => active && setHighMatchJobs(undefined));
    applicationService.getMyApplications()
      .then((apps) => active && setAppliedJobs(new Set(apps.map((a) => a.jobId))))
      .catch(() => {});
    return () => {
      active = false;
    };
  }, []);

  function notify(msg) {
    setToastMessage(msg);
    setTimeout(() => setToastMessage(null), 3500);
  }

  async function handleApply(job) {
    try {
      await applicationService.applyToVacancy(job.id);
      setAppliedJobs((prev) => new Set(prev).add(job.id));
      notify(`Postulación registrada en ${job.company} (${job.title}).`);
    } catch (err) {
      notify(err.message || 'No se pudo registrar la postulación. Inténtalo de nuevo.');
    }
  }

  function handleScrollToSection(targetId) {
    const el = document.getElementById(targetId);
    if (!el) return;

    el.scrollIntoView({ behavior: 'smooth', block: 'start' });

    // Indicador visual sutil para destacar la sección a la que se navegó
    el.classList.add('ring-2', 'ring-lime', 'ring-offset-4', 'rounded-2xl');
    setTimeout(() => {
      el.classList.remove('ring-2', 'ring-lime', 'ring-offset-4', 'rounded-2xl');
    }, 1800);
  }

  const dynamicStats = useMemo(
    () => [
      {
        label: 'Perfil Completado',
        value: profileLoading ? <LoadingDots /> : `${profileScore}%`,
        icon: 'bx-user-check',
        isProgress: !profileLoading,
        progressValue: profileScore,
        accent: 'green',
        onClick: () => handleScrollToSection('subir-cv'),
        actionText: 'Bajar a CV y perfil',
      },
      {
        label: 'Vacantes Guardadas',
        value: savedLoaded ? String(savedCount) : <LoadingDots />,
        icon: 'bxs-bookmark-star',
        accent: 'amber',
        onClick: () => handleScrollToSection('vacantes-guardadas'),
        actionText: 'Bajar a guardadas',
      },
      {
        label: 'Vacantes con alto Match',
        value: highMatchJobs === null ? <LoadingDots /> : highMatchJobs === undefined ? 'No disponible' : String(highMatchJobs.length),
        icon: 'bx-target-lock',
        accent: 'blue',
        onClick: () => handleScrollToSection('oportunidades'),
        actionText: 'Bajar a vacantes',
      },
    ],
    [profileScore, profileLoading, savedCount, savedLoaded, highMatchJobs]
  );

  return (
    <GraduatePortalLayout activePage="home">
      <main className="w-full pb-12 lg:pb-16">
        {/* ─── Hero Welcome Banner ─── */}
        <div className="mx-auto max-w-6xl px-5 pt-8 sm:px-8 lg:px-10">
          <GraduatePageHero
            photo={graduatePhotos.inicio}
            title={(
              <>
                ¡Hola{firstName && firstName !== 'Egresado' ? `, ${firstName}` : ''}!{' '}
                <span className="text-lime">Tenemos algunas vacantes para ti</span>
              </>
            )}
            subtitle="Aquí puedes ver un resumen de tu actividad, tus convocatorias guardadas, subir tu hoja de vida y explorar nuevas oportunidades."
          />
        </div>

        {/* ─── Main Content ─── */}
        <div className="mx-auto max-w-6xl px-5 pt-8 sm:px-8 sm:pt-10 lg:px-10 lg:pt-10">
          <div className="grid gap-8 sm:gap-10">
            {/* Stat Cards Row */}
            <section data-tour="grad-perfil-kpi" aria-label="Resumen de tu perfil">
              <div className="mb-5 flex flex-wrap items-end justify-between gap-3">
                <div>
                  <h2 className="m-0 font-display text-xl font-semibold tracking-tight text-ink">Resumen de actividad</h2>
                  <p className="m-0 mt-1 text-sm text-body-muted">Cómo va tu perfil y tu búsqueda de empleo.</p>
                </div>
              </div>
              <div className="grid gap-4 sm:grid-cols-2 sm:gap-5 lg:grid-cols-3">
                {dynamicStats.map((stat) => (
                  <DashboardStatCard key={stat.label} {...stat} />
                ))}
              </div>
            </section>

            {/* Resume Upload */}
            <div data-tour="grad-subir-cv">
              <ResumeUploadCard />
            </div>

            {/* ─── Sección de Vacantes Guardadas (Favoritas) ─── */}
            <SavedVacanciesSection
              onOpenJob={(job) => setDetailJob(job)}
              onApplyJob={handleApply}
              appliedJobIds={appliedJobs}
            />

            {/* Vacantes con 70 % o más de afinidad, en tarjetas como las guardadas */}
            <HighMatchVacanciesSection
              jobs={highMatchJobs}
              onOpenJob={(job) => setDetailJob(job)}
              onApplyJob={handleApply}
              appliedJobIds={appliedJobs}
              isSaved={isSaved}
              toggleSave={toggleSave}
            />
          </div>

          <p className="mt-8 border-t border-line-soft pt-5 text-xs leading-5 text-body-muted">
            Plataforma de vinculación laboral · Red de talento universitario institucional
          </p>
        </div>
      </main>

      {/* ─── Modal de Detalle de Vacante (Reutilizable para Ficha Completa) ─── */}
      <GridVacancyDetailModal
        job={detailJob}
        isOpen={Boolean(detailJob)}
        onClose={() => setDetailJob(null)}
        onApply={(job) => {
          handleApply(job);
        }}
        isApplied={detailJob ? appliedJobs.has(detailJob.id) : false}
        isSaved={detailJob ? isSaved(detailJob.id) : false}
        onToggleSave={(id) => {
          toggleSave(id)
            .then((saved) => notify(saved ? 'Vacante guardada en tus favoritos.' : 'Vacante eliminada de tus guardados.'))
            .catch((err) => notify(err.message));
        }}
        allJobs={savedJobs}
        onSelectJob={(newJob) => setDetailJob(newJob)}
      />

      {/* ─── Toast de Notificación Flotante ─── */}
      {toastMessage && (
        <div className="pointer-events-none fixed inset-x-0 bottom-6 z-[60] flex justify-center px-4">
          <div className="pointer-events-auto flex items-center gap-2 rounded-full bg-ink px-5 py-3 text-sm font-semibold text-white shadow-hero animate-in fade-in slide-in-from-bottom-2">
            <i className="bx bxs-check-circle text-lime text-lg" />
            {toastMessage}
          </div>
        </div>
      )}
    </GraduatePortalLayout>
  );
}
