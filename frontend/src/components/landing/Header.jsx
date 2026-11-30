import { useState } from 'react';
import { Link } from 'react-router-dom';
import BrandMark from '../common/BrandMark.jsx';

const navItems = [
  { label: 'Egresados', href: '#egresados' },
  { label: 'Empleadores', href: '#empleadores' },
  { label: 'Universidades', href: '#universidades' },
];

export default function Header() {
  const [menuOpen, setMenuOpen] = useState(false);

  function closeMenu() {
    setMenuOpen(false);
  }

  return (
    <header
      className="sticky top-0 z-30 border-b border-white/[0.08] bg-[#0b161b]/95 backdrop-blur-xs"
      id="inicio"
    >
      <nav
        className="mx-auto flex min-h-16 max-w-7xl flex-wrap items-center justify-between gap-x-6 px-5 py-3 sm:px-6 lg:flex-nowrap lg:px-10"
        aria-label="Navegación principal"
      >
        <a
          className="flex shrink-0 items-center gap-x-3 text-[#f3f6f7] no-underline"
          href="#inicio"
          aria-label="Vincula, inicio"
        >
          <BrandMark className="h-9" onDark />
          <span className="grid gap-y-0.5">
            <span className="font-display text-base font-medium leading-none tracking-[-0.01em] text-[#f3f6f7]">
              Vincula
            </span>
            <span className="text-xs leading-none text-[#8d9ea6]">
              Red de talento universitario
            </span>
          </span>
        </a>

        <button
          className="grid size-10 place-items-center rounded-lg border border-white/[0.12] text-xl text-[#f3f6f7] transition-colors duration-150 hover:bg-white/[0.06] lg:hidden"
          type="button"
          aria-expanded={menuOpen}
          aria-controls="site-navigation"
          aria-label={menuOpen ? 'Cerrar menú de navegación' : 'Abrir menú de navegación'}
          onClick={() => setMenuOpen((open) => !open)}
        >
          <i className={`bx ${menuOpen ? 'bx-x' : 'bx-menu'}`} aria-hidden="true" />
        </button>

        <div
          className={`${menuOpen ? 'flex' : 'hidden'} w-full flex-col gap-y-4 pb-2 pt-4 lg:flex lg:w-auto lg:flex-1 lg:flex-row lg:items-center lg:justify-between lg:gap-x-8 lg:pb-0 lg:pt-0`}
          id="site-navigation"
        >
          <ul className="m-0 flex list-none flex-col gap-y-1 p-0 lg:mx-auto lg:flex-row lg:items-center lg:gap-x-8">
            {navItems.map((item) => (
              <li key={item.href}>
                <a
                  className="block py-2 text-sm font-normal text-[#96a6ad] no-underline transition-colors duration-150 hover:text-[#f3f6f7] focus-visible:text-[#f3f6f7]"
                  href={item.href}
                  onClick={closeMenu}
                >
                  {item.label}
                </a>
              </li>
            ))}
          </ul>

          <div className="flex flex-wrap items-center gap-x-5 gap-y-3">
            <Link
              className="text-sm font-normal text-[#c7d1d6] no-underline transition-colors duration-150 hover:text-[#f3f6f7]"
              to="/login"
              onClick={closeMenu}
            >
              Iniciar sesión
            </Link>
            <a
              className="inline-flex h-9 items-center justify-center rounded-lg bg-[#336f24] px-4 text-sm font-medium text-white no-underline shadow-[inset_0_1px_0_rgba(255,255,255,0.14)] transition-[background-color,transform] duration-150 hover:bg-[#28571d] active:scale-[0.98]"
              href="#oportunidades"
              onClick={closeMenu}
            >
              Ver vacantes
            </a>
          </div>
        </div>
      </nav>
    </header>
  );
}
