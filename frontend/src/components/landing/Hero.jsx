import ProfileForm from '../ProfileForm.jsx';

const highlights = [
  { icon: 'bx-shield-quarter', label: 'Diplomas validados con Sello Digital' },
  { icon: 'bx-slider-alt', label: 'Afinidad calculada por competencias' },
  { icon: 'bx-list-check', label: 'Seguimiento en cuatro fases reales' },
];

export default function Hero() {
  return (
    <section
      className="relative isolate overflow-hidden bg-[#0b161b] py-14 text-[#f3f6f7] md:py-16 lg:pb-16 lg:pt-20"
      aria-labelledby="hero-title"
    >
      {/* Hero content grid */}
      <div className="relative mx-auto grid max-w-7xl items-center gap-12 px-5 md:px-6 lg:grid-cols-[1.08fr_.92fr] lg:gap-12 lg:px-10">
        {/* Left column — copy */}
        <div className="hero-copy max-w-2xl">
          <h1
            className="max-w-2xl font-display text-[clamp(2.35rem,4.6vw,3.75rem)] font-medium leading-[1.06] tracking-[-0.025em] text-[#f3f6f7]"
            id="hero-title"
          >
            Vinculación laboral verificada para{' '}
            <span className="text-[#b1cc74]">talento universitario</span>
          </h1>

          <p className="mt-6 max-w-[34rem] text-base font-normal leading-[1.6] text-[#96a6ad] sm:text-lg">
            Universidades acreditadas certifican digitalmente cada diploma y empresas auditadas publican convocatorias con salario transparente y seguimiento claro.
          </p>

          <div className="mt-8 flex flex-wrap items-center gap-x-3 gap-y-3">
            <a
              className="inline-flex h-12 items-center justify-center gap-x-2 rounded-lg bg-[#336f24] px-5 text-sm font-medium text-white no-underline shadow-[inset_0_1px_0_rgba(255,255,255,0.14)] transition-[background-color,transform] duration-150 hover:bg-[#28571d] active:scale-[0.98]"
              href="#oportunidades"
            >
              <span>Explorar vacantes</span>
              <i className="bx bx-right-arrow-alt text-lg" aria-hidden="true" />
            </a>
            <a
              className="inline-flex h-12 items-center justify-center rounded-lg border border-white/[0.12] bg-white/[0.04] px-5 text-sm font-medium text-[#f3f6f7] no-underline transition-colors duration-150 hover:bg-white/[0.08]"
              href="#capacidades"
            >
              Cómo funciona
            </a>
          </div>

          <ul
            className="mt-12 grid list-none gap-x-5 gap-y-4 border-t border-white/[0.08] p-0 pt-6 text-sm text-[#96a6ad] sm:grid-cols-3"
            aria-label="Funciones principales"
          >
            {highlights.map((item) => (
              <li key={item.label} className="flex items-start gap-x-2.5">
                <i
                  className={`bx ${item.icon} mt-0.5 shrink-0 text-base text-[#8d9ea6]`}
                  aria-hidden="true"
                />
                <span className="leading-5">{item.label}</span>
              </li>
            ))}
          </ul>
        </div>

        {/* Right column — profile form panel */}
        <div className="hero-panel relative z-10 mx-auto w-full max-w-[500px]">
          <ProfileForm />
        </div>
      </div>
    </section>
  );
}
