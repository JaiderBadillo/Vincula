import { useEffect } from 'react';
import { useSearchParams } from 'react-router-dom';

/**
 * Abre el elemento que trae la dirección (?postulacion=<id>, ?empresa=<id>…), p. ej. desde una notificación.
 * `open(id)` devuelve true cuando ya lo mostró; mientras devuelva false (datos aún cargando) se reintenta
 * cada vez que cambian `deps`. Al abrirlo se quita el parámetro: volver a pulsar la notificación lo abre otra vez.
 */
export function useDeepLink(name, open, deps = []) {
  const [params, setParams] = useSearchParams();
  const value = params.get(name);
  useEffect(() => {
    if (!value || !open(value)) return;
    setParams((current) => {
      const next = new URLSearchParams(current);
      next.delete(name);
      return next;
    }, { replace: true });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [value, ...deps]);
}
