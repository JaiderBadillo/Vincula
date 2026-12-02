import { formatClosingLabel } from '../../utils/formatters.js';

// Misma tarjeta para guardadas (clara) y alto match (oscura, con los colores de la marca).
const TONES = {
  light: {
    card: 'border-line bg-white shadow-card hover:shadow-hero hover:border-green/40',
    title: 'text-ink group-hover:text-green-dark', company: 'text-ink', muted: 'text-secondary', strong: 'text-ink',
    salary: 'bg-emerald-50 text-emerald-800 border-emerald-200', match: 'bg-lime/25 text-ink border-lime/40',
    divider: 'border-line-soft', actions: 'border-line',
    open: 'border-line bg-page hover:bg-white hover:text-green-dark text-ink',
    bookmark: 'text-green hover:text-rose-600 hover:bg-rose-50 hover:border-rose-200',
  },
  dark: {
    card: 'border-ink bg-ink text-white shadow-card hover:shadow-hero hover:border-lime/50',
    title: 'text-white group-hover:text-lime', company: 'text-white', muted: 'text-white/65', strong: 'text-white',
    salary: 'bg-white/10 text-white border-white/15', match: 'bg-lime text-ink border-lime',
    divider: 'border-white/10', actions: 'border-white/10',
    open: 'border-white/20 bg-white/5 hover:bg-white/10 text-white',
    bookmark: 'text-lime hover:text-white hover:bg-white/10 hover:border-white/20',
  },
};

export default function VacancyCard({ job, tone = 'light', isApplied = false, onOpen, onApply, bookmark }) {
  const t = TONES[tone];
  return (
    <article className={`group relative flex flex-col justify-between rounded-2xl border p-5 transition-all ${t.card}`}>
      <div>
        <div className="flex items-start justify-between gap-3">
          <div className="flex items-center gap-3 min-w-0">
            <span className={`grid size-11 shrink-0 place-items-center rounded-xl text-xs font-bold font-display shadow-xs ${tone === 'dark' ? 'bg-white/10 text-lime' : job.companyLogoBg}`}>
              {(job.companyShort || job.company || '').slice(0, 3).toUpperCase()}
            </span>
            <div className="min-w-0">
              <div className="flex items-center gap-1.5 truncate">
                <span className={`font-display text-sm font-bold truncate ${t.company}`}>{job.company}</span>
                {job.companyVerified && (
                  <i className={`bx bxs-badge-check text-xs shrink-0 ${tone === 'dark' ? 'text-lime' : 'text-green-dark'}`} title="Empresa verificada" />
                )}
              </div>
              <span className={`block text-[0.68rem] truncate mt-0.5 ${t.muted}`}>
                {job.city} · <strong className={`font-semibold ${t.strong}`}>{job.mode}</strong>
              </span>
            </div>
          </div>
          {bookmark && (
            <button
              type="button"
              onClick={bookmark.onToggle}
              className={`grid size-8 shrink-0 place-items-center rounded-lg border border-transparent transition-colors cursor-pointer ${t.bookmark}`}
              title={bookmark.title}
              aria-label={bookmark.title}
              aria-pressed={bookmark.active}
            >
              <i className={`bx ${bookmark.active ? 'bxs-bookmark-star' : 'bx-bookmark'} text-lg`} />
            </button>
          )}
        </div>

        <h3
          onClick={() => onOpen(job)}
          className={`m-0 mt-3.5 font-display text-base font-bold transition-colors line-clamp-2 cursor-pointer leading-snug ${t.title}`}
          title="Haz clic para ver la ficha completa"
        >
          {job.title}
        </h3>

        <div className="mt-3 flex flex-wrap items-center gap-2">
          <span className={`inline-flex items-center gap-1 rounded-lg border px-2.5 py-1 text-[0.72rem] font-bold ${t.salary}`}>
            <i className="bx bx-credit-card-front text-xs" />
            {job.salaryFormatted}
          </span>
          {job.utsMatch != null && (
            <span className={`inline-flex items-center gap-1 rounded-lg border px-2.5 py-1 text-[0.72rem] font-extrabold ${t.match}`}>
              <i className="bx bxs-bolt text-xs" />
              {job.utsMatch}% Match Perfil
            </span>
          )}
        </div>

        <div className={`mt-3 pt-3 border-t flex items-center justify-between text-xs ${t.divider} ${t.muted}`}>
          <span className="flex items-center gap-1 text-[0.7rem]">
            <i className="bx bx-time text-xs" />
            {job.daysRemaining != null ? <strong>{formatClosingLabel(job.daysRemaining)}</strong> : job.mode}
          </span>
          <span className="text-[0.68rem]">{job.contractType}</span>
        </div>
      </div>

      <div className={`mt-4 pt-3 border-t flex items-center gap-2 ${t.actions}`}>
        <button
          type="button"
          onClick={() => onOpen(job)}
          className={`flex-1 rounded-xl border py-2 px-3 text-xs font-bold transition-colors cursor-pointer text-center shadow-2xs ${t.open}`}
        >
          Ver ficha completa
        </button>
        <button
          type="button"
          onClick={() => onApply(job)}
          className={`rounded-xl py-2 px-3.5 text-xs font-bold transition-colors cursor-pointer flex items-center gap-1.5 ${
            isApplied ? 'bg-emerald-100 text-emerald-800 border border-emerald-300' : 'bg-green hover:bg-green-dark text-white shadow-2xs'
          }`}
          title={isApplied ? 'Ya te postulaste' : 'Postulación rápida con perfil verificado'}
        >
          <i className={`bx ${isApplied ? 'bx-check' : 'bx-send'} text-sm`} />
          <span>{isApplied ? 'Postulado' : 'Postularme'}</span>
        </button>
      </div>
    </article>
  );
}
