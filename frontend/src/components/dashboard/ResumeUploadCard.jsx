import { useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import { graduateProfileService } from '../../services/graduateProfileService.js';
import { useProfile } from '../../hooks/useProfile.js';
import CvSuggestions from '../profile/CvSuggestions.jsx';

export default function ResumeUploadCard() {
  const inputRef = useRef(null);
  const { profile, updateProfile, loading, loadError } = useProfile();
  const [uploaded, setUploaded] = useState(null);
  const [message, setMessage] = useState('');
  const [error, setError] = useState('');
  const [saving, setSaving] = useState(false);
  const cvs = profile.cvs || [];
  const saved = cvs.length;
  const primaryCv = cvs.find((cv) => cv.primary) || cvs[0] || null;
  const hasSavedCv = saved > 0;

  async function handleFileChange(event) {
    const input = event.target;
    const file = input.files?.[0];
    input.value = '';
    if (!file) return;

    const hasPdfExtension = file.name.toLowerCase().endsWith('.pdf');
    const isPdf = file.type === 'application/pdf' || (!file.type && hasPdfExtension);
    if (!isPdf) return setError('Selecciona un archivo PDF para continuar.');
    if (file.size > 5 * 1024 * 1024) return setError('El archivo supera los 5 MB.');

    setError('');
    setMessage('');
    setSaving(true);
    try {
      const result = await graduateProfileService.uploadCv(file);
      updateProfile((p) => ({ ...p, cvs: result.cvs }));
      setMessage(`Guardada en tu perfil: ${file.name}`);
      setUploaded(file);
    } catch (err) {
      setError(err.message);
    } finally {
      setSaving(false);
    }
  }

  if (hasSavedCv && !uploaded) {
    return (
      <section
        className="relative isolate overflow-hidden rounded-card border border-line bg-ink px-6 py-5 text-white shadow-card sm:px-8 sm:py-6 scroll-mt-24 transition-all duration-300"
        id="subir-cv"
        aria-labelledby="resume-card-title"
      >
        <div className="relative z-10 flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <div className="flex items-start gap-4 min-w-0">
            <div className="grid size-11 shrink-0 place-items-center rounded-xl border border-lime/25 bg-lime/10 text-2xl text-lime" aria-hidden="true">
              <i className="bx bx-check-circle" />
            </div>
            <div className="min-w-0">
              <div className="flex flex-wrap items-center gap-2">
                <h2 className="m-0 font-display text-lg font-semibold leading-snug tracking-[-0.02em]" id="resume-card-title">
                  Tu hoja de vida está lista
                </h2>
                <span className="inline-flex items-center rounded-full border border-lime/30 bg-lime/15 px-2.5 py-0.5 text-[0.68rem] font-semibold text-lime">
                  {saved} {saved === 1 ? 'versión guardada' : 'versiones guardadas'}
                </span>
              </div>
              <p className="m-0 mt-1 truncate text-sm text-white/75" title={primaryCv?.fileName || ''}>
                {primaryCv?.fileName
                  ? <>Principal: <strong className="font-semibold text-white">{primaryCv.fileName}</strong></>
                  : 'Ya tienes una hoja de vida activa en tu perfil para postularte.'}
              </p>
            </div>
          </div>

          <Link
            to="/dashboard/perfil#subir-cv"
            className="inline-flex min-h-10 shrink-0 items-center justify-center gap-2 rounded-control border border-white/20 bg-white/10 px-4 py-2.5 font-display text-xs font-semibold text-white no-underline transition-colors hover:bg-white/20 sm:text-sm"
          >
            <span>Gestionar en Mi Perfil & CV</span>
            <i className="bx bx-right-arrow-alt text-lg text-lime" aria-hidden="true" />
          </Link>
        </div>
      </section>
    );
  }

  return (
    <section
      className="group relative isolate overflow-hidden rounded-card border border-line bg-ink p-6 text-white shadow-card sm:p-8 lg:p-9 scroll-mt-24 transition-all duration-300"
      id="subir-cv"
      aria-labelledby="resume-card-title"
    >
      {/* Background image with fade */}
      <div className="pointer-events-none absolute inset-0 z-0" aria-hidden="true">
        <img
          className="size-full object-cover object-[center_25%] opacity-20"
          src="https://images.pexels.com/photos/3184292/pexels-photo-3184292.jpeg?auto=compress&cs=tinysrgb&w=1200&q=75"
          alt=""
          loading="lazy"
          decoding="async"
        />
        <div className="absolute inset-0 bg-gradient-to-r from-ink via-ink/95 to-ink/70" />
      </div>

      {/* Decorative elements */}
      <div className="featured-rings pointer-events-none absolute inset-0 z-0" aria-hidden="true"><span /><span /></div>

      <div className="relative z-10 flex flex-col gap-7 sm:flex-row sm:items-start sm:justify-between sm:gap-8">
        <div className="max-w-2xl">
          <div className="mb-5 grid size-12 place-items-center rounded-xl border border-white/15 bg-white/10 text-2xl text-lime" aria-hidden="true">
            <i className="bx bx-file-blank" />
          </div>
          <h2 className="font-display text-xl font-semibold leading-snug tracking-[-0.03em] sm:text-2xl" id="resume-card-title">
            Activa tu motor de búsqueda.
          </h2>
          <p className="mt-3 max-w-2xl text-sm leading-6 text-white/70 sm:text-base sm:leading-7">
            Sube tu hoja de vida en formato PDF para tenerla en tu perfil. Tu afinidad con las vacantes se calcula con tu programa y las habilidades que registres.
          </p>
        </div>

        <div className="flex shrink-0 flex-col items-start gap-3 sm:items-end">
          <span className="inline-flex items-center gap-2 rounded-full border border-white/15 bg-white/10 px-3 py-1.5 text-xs font-semibold text-white/80 backdrop-blur-sm">
            <i className="bx bx-lock-alt text-base text-lime" aria-hidden="true" />
            Archivo PDF
          </span>
          <input
            className="sr-only"
            ref={inputRef}
            type="file"
            accept="application/pdf,.pdf"
            aria-label="Seleccionar hoja de vida en formato PDF"
            aria-describedby="resume-upload-help"
            onChange={handleFileChange}
          />
          <button
            className="inline-flex min-h-11 items-center justify-center gap-2 rounded-control bg-lime px-6 py-4 font-display text-sm font-semibold text-ink shadow-none transition-colors hover:bg-lime/85 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-white"
            type="button"
            aria-describedby="resume-upload-help"
            onClick={() => inputRef.current?.click()}
            disabled={saving}
          >
            {saving ? 'Subiendo…' : 'Subir Hoja de Vida (PDF)'}
            <i className="bx bx-upload text-xl" aria-hidden="true" />
          </button>
        </div>
      </div>

      {uploaded && (
        <div className="relative z-10 mt-6">
          {/* Sin el perfil del servidor, agregar sobrescribiría lo que ya tiene. */}
          <CvSuggestions file={uploaded} profile={profile} updateProfile={updateProfile} disabled={loading || Boolean(loadError)} />
        </div>
      )}

      <div className="relative z-10 mt-7 flex flex-col gap-2 border-t border-white/15 pt-5 text-sm sm:flex-row sm:items-center sm:justify-between">
        <p className="text-white/50" id="resume-upload-help">
          Máximo 5 MB. Puedes gestionar tus versiones en{' '}
          <Link to="/dashboard/perfil#subir-cv" className="font-semibold text-lime underline-offset-4 hover:underline">
            Mi Perfil & CV
          </Link>
          .
        </p>
        <p className="font-medium text-white/80" role={error ? 'alert' : 'status'} aria-live={error ? 'assertive' : 'polite'}>
          {error || message || (saved ? `${saved} ${saved === 1 ? 'versión guardada' : 'versiones guardadas'} en tu perfil.` : 'Aún no has subido una hoja de vida.')}
        </p>
      </div>
    </section>
  );
}
