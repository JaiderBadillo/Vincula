export default function VisibilityCard({ profile, updateProfile, notify }) {
  const setPrivacy = (changes) => updateProfile((p) => ({ ...p, privacy: { ...p.privacy, ...changes } }));

  function toggleOpenToWork(value) {
    updateProfile((p) => ({ ...p, openToWork: value }));
    notify(value ? 'Las empresas donde te postulas verán que estás disponible.' : 'Ocultaste tu disponibilidad.');
  }

  return (
    <section id="visibilidad" aria-labelledby="visibility-title" className="profile-card overflow-hidden rounded-[1.25rem] border border-line bg-white shadow-card">
      {/* Image header */}
      <div className="relative h-44 overflow-hidden bg-ink">
        <img src="/images/profile/open-to-work.jpg" alt="" className="profile-zoom-img absolute inset-0 size-full object-cover object-[60%_30%]" loading="lazy" decoding="async" />
        <div className="absolute inset-0 bg-gradient-to-t from-ink via-ink/50 to-transparent" aria-hidden="true" />
        <div className="absolute inset-x-0 bottom-0 flex items-end justify-between gap-3 p-5 text-white">
          <div>
            <p className="m-0 mb-1 inline-flex items-center gap-2 text-xs font-semibold text-white/85">
              <span className={`size-2 rounded-full ${profile.openToWork ? 'bg-lime' : 'bg-white/40'}`} aria-hidden="true" />
              {profile.openToWork ? 'Disponible' : 'No disponible'}
            </p>
            <h2 id="visibility-title" className="m-0 font-display text-lg font-semibold leading-tight">Disponible para trabajar</h2>
          </div>
          <label className="relative inline-flex shrink-0 cursor-pointer" aria-label="Disponible para trabajar">
            <input type="checkbox" role="switch" className="peer sr-only" checked={profile.openToWork} onChange={(e) => toggleOpenToWork(e.target.checked)} />
            <span className="h-7 w-12 rounded-full border border-white/30 bg-white/20 backdrop-blur transition-colors peer-checked:border-lime peer-checked:bg-lime" />
            <span className="absolute left-1 top-1 size-5 rounded-full bg-white shadow transition-transform peer-checked:translate-x-5 peer-checked:bg-ink" />
          </label>
        </div>
      </div>

      <div className="p-5">
        <label htmlFor="privacy-contact" className="mb-1.5 block text-sm font-semibold text-ink">Mostrar mi correo y teléfono</label>
        <select
          id="privacy-contact"
          className="w-full rounded-control border border-line bg-white px-3 py-2.5 text-sm text-ink outline-none focus:border-green"
          value={profile.privacy.showContact === 'none' ? 'none' : 'applications'}
          onChange={(e) => setPrivacy({ showContact: e.target.value })}
        >
          <option value="applications">A las empresas donde me postulo</option>
          <option value="none">A ninguna empresa</option>
        </select>
        <p className="m-0 mt-2 text-xs text-body-muted">
          Tu hoja de vida y los enlaces que agregues se entregan tal como estén. La plataforma te sigue avisando por correo.
        </p>
      </div>
    </section>
  );
}
