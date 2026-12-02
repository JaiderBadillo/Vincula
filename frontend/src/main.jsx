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

createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
