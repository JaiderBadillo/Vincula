/**
 * Logo oficial de Vincula (public/logo-vincula.png): la V en su cuadro azul, que se ve igual sobre fondos
 * claros u oscuros. Es decorativo: el enlace que lo contiene ya lleva aria-label.
 */
export default function BrandMark({ className = 'h-9' }) {
  return (
    <img
      src="/logo-vincula.png"
      alt=""
      aria-hidden="true"
      width="256"
      height="256"
      className={`w-auto shrink-0 select-none object-contain ${className}`}
    />
  );
}
