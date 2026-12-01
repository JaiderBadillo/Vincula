import { useEffect, useState } from 'react';
import LoadingDots from '../components/common/LoadingDots.jsx';
import { Link } from 'react-router-dom';
import InstitutionPortalLayout from '../components/institution/InstitutionPortalLayout.jsx';
import InstitutionPageHero from '../components/institution/InstitutionPageHero.jsx';
import { Bar, Card, Empty, Kpi, LoadState, pct, shortDate, useLoad } from '../components/institution/ui.jsx';
import { advisorPhotos } from '../data/institutionImages.js';
import { authService } from '../services/authService.js';
import { institutionService } from '../services/institutionService.js';
import { plural } from '../utils/formatters.js';

const loadPanel = () => institutionService.getPanel();

export default function InstitutionDashboardPage() {
  const panel = useLoad(loadPanel);
  const [pending, setPending] = useState({ items: [], total: 0, loaded: false });
  const advisorName = authService.getCurrentUser()?.nombre || 'Coordinación IES';
  const p = panel.data;

  useEffect(() => {
    let alive = true;
    institutionService.getPendingGraduates({ estado: 'pendiente', limit: 5 }).then((res) => {
      if (alive) setPending({ items: res.items || [], total: res.resumen_estados?.pendientes ?? res.total ?? 0, loaded: true });
    }).catch(() => { if (alive) setPending({ items: [], total: 0, loaded: true, failed: true }); }); // la tarjeta muestra "sin pendientes" y el panel sigue funcionando
    return () => { alive = false; };
  }, []);

  // Mientras no hay respuesta: puntos. Si falló: se dice, nunca un 0 inventado.
  const fromPanel = (value) => (p ? value : panel.error ? 'No disponible' : <LoadingDots />);
  const queue = !pending.loaded ? <LoadingDots /> : pending.failed ? 'No disponible' : pending.total;

  const modules = [
    { to: '/institucion/estudiantes/solicitudes', icon: 'bx-user-check', title: 'Validar egresados', text: 'Aprobar o rechazar cuentas y diplomas.', badge: pending.loaded && !pending.failed ? plural(pending.total, 'pendiente') : '' },
    { to: '/institucion/estudiantes/seguimiento', icon: 'bx-history', title: 'Seguimiento de egresados', text: 'Estado laboral y postulaciones de cada egresado.', badge: p ? `${p.resumen.egresados} egresados` : '' },
    { to: '/institucion/empresas/solicitudes', icon: 'bx-buildings', title: 'Convenios con empresas', text: 'Revisar solicitudes de convenio.', badge: p ? `${p.convenios_pendientes} en espera` : '' },
    { to: '/institucion/empresas/seguimiento', icon: 'bx-line-chart', title: 'Seguimiento a empresas', text: 'Vacantes para tus programas y su embudo.', badge: p ? `${p.vacantes_abiertas} vacantes abiertas` : '' },
    { to: '/institucion/estudiantes/estadisticas', icon: 'bx-bar-chart-alt-2', title: 'Estadísticas de colocación', text: 'Tasa, tiempos, salarios y empresas.', badge: p ? pct(p.resumen.tasa) : '' },
    { to: '/institucion/mercado-laboral/competencias', icon: 'bx-radar', title: 'Mercado laboral', text: 'Qué piden las empresas y qué cubre cada programa.', badge: '' },
  ];

  return (
    <InstitutionPortalLayout activePage="dashboard">
      <main className="w-full pb-20">
        <div className="mx-auto max-w-7xl space-y-8 px-5 pt-8 sm:px-8 lg:px-10">
          <InstitutionPageHero
            title={`¡Bienvenido(a), ${advisorName}!`}
            subtitle="Supervisa la inserción laboral de los egresados, valida solicitudes en cola y revisa las empresas que contratan."
            photo={advisorPhotos.dashboard}
            stats={[
              { value: fromPanel(p?.resumen.egresados.toLocaleString('es-CO')), label: 'Egresados' },
              { value: fromPanel(p && pct(p.resumen.tasa)), label: 'Vinculación' },
              { value: fromPanel(p?.vacantes_abiertas), label: 'Vacantes' },
              { value: queue, label: 'En cola' },
            ]}
            actions={
              <Link to="/institucion/estudiantes/solicitudes" data-tour="ies-atender-solicitudes"
                className="inline-flex items-center gap-2 rounded-xl bg-lime px-4 py-2.5 text-xs font-bold text-ink no-underline shadow-xs hover:bg-lime/85">
                <i className="bx bx-check-shield text-base" /><span>Atender solicitudes ({queue})</span>
              </Link>
            }
          />

          <LoadState {...panel}>
            {p && (
              <section data-tour="ies-kpis" className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
                <Kpi icon="bx-group" label="Egresados registrados" value={p.resumen.egresados.toLocaleString('es-CO')} hint={`+${p.egresados_nuevos_mes} registrados este mes`} />
                <Kpi icon="bx-briefcase" label="Vacantes para tus programas" value={p.vacantes_abiertas} hint={`+${p.vacantes_nuevas_semana} publicadas esta semana`} />
                <Kpi icon="bx-user-check" label="Egresados con empleo" value={p.resumen.colocados.toLocaleString('es-CO')} hint={`${pct(p.resumen.tasa)} · +${p.contrataciones_mes} en los últimos 30 días`} />
                <Kpi icon="bx-search-alt" label="En búsqueda" value={(p.resumen.egresados - p.resumen.colocados).toLocaleString('es-CO')} hint={`${p.postulando} postulando activamente`} />
              </section>
            )}
          </LoadState>

          <section className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3" aria-label="Módulos del asesor">
            {modules.map((m) => (
              <Link key={m.to} to={m.to} className="group flex flex-col rounded-xl border border-line bg-white p-5 no-underline transition-colors hover:border-ink/40">
                <div className="flex items-baseline justify-between gap-3">
                  <h3 className="m-0 font-display text-base font-semibold text-ink">{m.title}</h3>
                  <span className="text-lg text-secondary transition-transform group-hover:translate-x-1 group-hover:text-ink" aria-hidden="true">→</span>
                </div>
                {m.badge && <p className="m-0 mt-4 font-display text-2xl font-semibold tracking-tight text-green-dark">{m.badge}</p>}
                <p className={`m-0 text-sm leading-relaxed text-body-muted ${m.badge ? 'mt-1' : 'mt-4'}`}>{m.text}</p>
              </Link>
            ))}
          </section>

          <div className="grid gap-6 lg:grid-cols-2">
            <Card title="Validación de egresados" note="Cuentas y diplomas por revisar" action={<Link to="/institucion/estudiantes/solicitudes" className="text-xs font-bold text-green-dark no-underline hover:underline">Ver todas ({queue}) →</Link>}>
              {!pending.loaded ? <Empty>Cargando <LoadingDots /></Empty> : pending.items.length === 0 ? <Empty>No hay egresados pendientes de validación.</Empty> : (
                <ul className="m-0 list-none divide-y divide-line-soft p-0">
                  {pending.items.map((r) => (
                    <li key={r.id_academico} className="flex items-center justify-between gap-3 py-3">
                      <span className="min-w-0">
                        <span className="block truncate text-xs font-bold text-ink">{r.nombre_completo}</span>
                        <span className="block truncate text-[0.68rem] text-secondary">{r.carrera || r.nombre_programa} · Grado {r.ano_graduacion}</span>
                      </span>
                      <span className="shrink-0 text-[0.68rem] text-secondary">{shortDate(r.creado_en)}</span>
                    </li>
                  ))}
                </ul>
              )}
            </Card>

            <Card title="Convenios en cola" note="Solicitudes de empresas por revisar" action={<Link to="/institucion/empresas/solicitudes" className="text-xs font-bold text-green-dark no-underline hover:underline">Ver todas ({fromPanel(p?.convenios_pendientes)}) →</Link>}>
              {!p?.convenios_recientes.length ? <Empty>No hay solicitudes de convenio pendientes.</Empty> : (
                <ul className="m-0 list-none divide-y divide-line-soft p-0">
                  {p.convenios_recientes.map((s) => (
                    <li key={s.id} className="flex items-center justify-between gap-3 py-3">
                      <span className="min-w-0">
                        <span className="block truncate text-xs font-bold text-ink">{s.empresa.nombre}</span>
                        <span className="block truncate text-[0.68rem] text-secondary">NIT {s.empresa.nit} · {s.tipo_convenio}</span>
                      </span>
                      <span className="shrink-0 text-[0.68rem] text-secondary">{shortDate(s.solicitado_en)}</span>
                    </li>
                  ))}
                </ul>
              )}
            </Card>
          </div>

          <Card title="Empleabilidad por facultad" note="Egresados contratados a través de Vincula"
            action={<Link to="/institucion/estudiantes/estadisticas" className="text-xs font-bold text-green-dark no-underline hover:underline">Reporte completo →</Link>}>
            {!p?.facultades.length ? <Empty>Aún no hay egresados registrados en tus facultades.</Empty> : (
              <div className="grid gap-4 md:grid-cols-2">
                {p.facultades.map((f) => (
                  <div key={f.id} className="space-y-2 rounded-xl border border-line-soft bg-page/60 p-4">
                    <div className="flex items-center justify-between gap-2">
                      <strong className="truncate text-sm text-ink">{f.nombre}</strong>
                      <span className="font-display text-base font-bold text-green-dark">{pct(f.tasa)}</span>
                    </div>
                    <Bar value={f.tasa} />
                    <p className="m-0 text-[0.68rem] text-secondary">{plural(f.colocados, 'contratado')} de {plural(f.egresados, 'egresado')}</p>
                  </div>
                ))}
              </div>
            )}
          </Card>
        </div>
      </main>
    </InstitutionPortalLayout>
  );
}
