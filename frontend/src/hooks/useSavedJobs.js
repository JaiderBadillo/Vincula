import { useCallback, useEffect, useState } from 'react';
import { vacancyService } from '../services/vacancyService.js';
import { mapPublicVacancy } from '../utils/publicVacancies.js';
import { mapVacancyDetail } from '../utils/vacancyDetail.js';

// La lista vive en la cuenta (RF-031). El evento avisa a las otras pantallas abiertas para que la recarguen.
const SYNC_EVENT = 'vincula:saved-jobs-updated';
// La versión anterior guardaba en el navegador, con la misma clave para todas las cuentas.
const OLD_STORAGE_KEY = 'vincula.savedJobs.v1';

export function useSavedJobs() {
  const [savedIds, setSavedIds] = useState([]);
  const [jobs, setJobs] = useState([]);
  const [loaded, setLoaded] = useState(false);

  useEffect(() => {
    try {
      window.localStorage.removeItem(OLD_STORAGE_KEY);
    } catch {
      // sin almacenamiento no hay nada que limpiar
    }
    let active = true;
    let latest = 0;
    function load() {
      const request = ++latest;
      vacancyService
        .getFavorites()
        .then((list) => {
          if (!active || request !== latest) return;
          setSavedIds(list.map((v) => v.id));
          // La ficha necesita requisitos y competencias; la tarjeta, los campos del catálogo público.
          setJobs(list.map((v) => ({ ...mapVacancyDetail(v), ...mapPublicVacancy(v) })));
          setLoaded(true);
        })
        .catch(() => {
          // Sin sesión de egresado o sin red: no se muestran favoritas de nadie.
          if (!active || request !== latest) return;
          setSavedIds([]);
          setJobs([]);
          setLoaded(true);
        });
    }
    load();
    window.addEventListener(SYNC_EVENT, load);
    return () => {
      active = false;
      window.removeEventListener(SYNC_EVENT, load);
    };
  }, []);

  /** Guarda o quita en el servidor; lanza el error para que la pantalla lo muestre. */
  const setSaved = useCallback(async (jobId, saved) => {
    setSavedIds((current) => (saved ? [...current.filter((id) => id !== jobId), jobId] : current.filter((id) => id !== jobId)));
    try {
      await vacancyService.setFavorite(jobId, saved);
    } finally {
      window.dispatchEvent(new Event(SYNC_EVENT)); // recarga: confirma o deshace el cambio
    }
  }, []);

  const isSaved = useCallback((jobId) => savedIds.includes(jobId), [savedIds]);
  const toggleSave = useCallback(
    async (jobId) => {
      const saved = !savedIds.includes(jobId);
      await setSaved(jobId, saved);
      return saved;
    },
    [savedIds, setSaved],
  );
  const removeSaved = useCallback((jobId) => setSaved(jobId, false).catch(() => {}), [setSaved]);

  const savedJobs = jobs.filter((job) => savedIds.includes(job.id));

  return {
    savedIds,
    savedJobs,
    savedCount: savedJobs.length,
    savedLoaded: loaded,
    isSaved,
    toggleSave,
    removeSaved,
  };
}
