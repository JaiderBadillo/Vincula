/** Tres puntos que se mueven mientras llega un dato: nunca se muestra un 0 o un guion que no es real. */
export default function LoadingDots({ label = 'Cargando' }) {
  return (
    <span className="loading-dots" role="status" aria-label={label}>
      <span aria-hidden="true">.</span><span aria-hidden="true">.</span><span aria-hidden="true">.</span>
    </span>
  );
}

/** El valor si ya cargó; si no, los puntos. */
export const shown = (ready, value) => (ready ? value : <LoadingDots />);
