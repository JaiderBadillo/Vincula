import React from 'react';
import { createRoot } from 'react-dom/client';
import App from './App.jsx';
import './index.css';
import { authService } from './services/authService.js';
import { createSessionFetch } from './services/session.js';
import { installHttpErrorMessages } from './utils/httpErrors.js';

// Debajo de la sesión: la renovación sigue viendo los códigos reales; solo cambia el texto del error
installHttpErrorMessages(window);

window.fetch = createSessionFetch({
  apiBase: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1',
  fetchImpl: window.fetch.bind(window),
  origin: window.location.origin,
  locks: navigator.locks,
  getToken: () => authService.getToken(),
  saveSession: (data) => authService.saveSession(data),
  onExpired: () => {
    if (!authService.getToken()) return;
    authService.logout();
    window.location.assign('/login?logout=1');
  },
});

/** Un error al pintar una vista deja un aviso con salida, no la página en blanco. */
class RenderErrorBoundary extends React.Component {
  state = { failed: false };

  static getDerivedStateFromError() {
    return { failed: true };
  }

  componentDidCatch(error) {
    console.error('[Vincula] Error al mostrar la vista:', error);
  }

  render() {
    if (!this.state.failed) return this.props.children;
    return (
      <main className="grid min-h-screen place-items-center bg-page p-6 text-center">
        <div className="max-w-md">
          <h1 className="m-0 font-display text-xl font-bold text-ink">No se pudo mostrar esta página</h1>
          <p className="m-0 mt-2 text-sm text-secondary">Ocurrió un error al cargar la vista. Recarga para intentarlo de nuevo; tus datos no se perdieron.</p>
          <button type="button" onClick={() => window.location.reload()}
            className="mt-5 cursor-pointer rounded-xl bg-ink px-5 py-2.5 text-sm font-bold text-white hover:bg-ink-soft">
            Recargar
          </button>
        </div>
      </main>
    );
  }
}

createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <RenderErrorBoundary>
      <App />
    </RenderErrorBoundary>
  </React.StrictMode>,
);
