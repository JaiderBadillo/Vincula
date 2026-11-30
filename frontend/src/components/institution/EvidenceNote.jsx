import { formatApplicationDate, plural } from '../../utils/formatters.js';

/** De dónde sale cada cifra del tablero de brechas y si la muestra alcanza (RF-014, RF-041). */
export default function EvidenceNote({ report }) {
  const n = report.total_vacantes_analizadas;
  const period = report.periodo_desde
    ? ` publicadas entre el ${formatApplicationDate(report.periodo_desde)} y el ${formatApplicationDate(report.periodo_hasta)}`
    : '';
  return (
    <div className="space-y-2 text-xs text-secondary">
      {!report.muestra_suficiente && (
        <p role="status" className="m-0 rounded-xl border border-amber-200 bg-amber-50 px-3 py-2 font-semibold text-amber-900">
          Evidencia insuficiente: {plural(n, 'vacante analizada', 'vacantes analizadas')} de un mínimo de {report.muestra_minima}. Lee las cifras como indicio, no como conclusión.
        </p>
      )}
      <ul className="m-0 list-disc space-y-0.5 pl-4">
        <li><strong className="text-ink">Demanda observada:</strong> {plural(n, 'vacante única abierta', 'vacantes únicas abiertas')} dirigidas al programa{period}.</li>
        <li><strong className="text-ink">Competencias inferidas de la malla:</strong> {report.pensum_registrado ? `${report.pensum_version || 'pensum registrado'}, ${plural(report.total_asignaturas, 'asignatura')}` : 'sin pensum registrado'}. «Solo el área» es una equivalencia, no la herramienta exacta.</li>
        <li><strong className="text-ink">Declaradas por egresados:</strong> {report.egresados_con_habilidades} de {plural(report.egresados_del_programa, 'egresado')} registran habilidades en su perfil.</li>
      </ul>
    </div>
  );
}
