import { useState } from 'react';
import { Link, useLocation } from 'react-router-dom';
import { extractErrorMessage } from '../services/authService.js';
import BrandMark from '../components/common/BrandMark.jsx';

const API = import.meta.env?.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';

/** Página a la que lleva el correo de registro (RF-001). El token va en el fragmento: no queda en registros del servidor. */
export default function ActivateAccountPage() {
  const token = new URLSearchParams(useLocation().hash.slice(1)).get('token') || '';
  const [state, setState] = useState({ busy: false, done: '', error: token ? '' : 'Este enlace no es válido. Usa el botón del correo que te enviamos.' });

  async function activate() {
    setState({ busy: true, done: '', error: '' });
    try {
      const res = await fetch(`${API}/auth/activar`, {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ token }),
      });
      const body = await res.json().catch(() => ({}));
      if (!res.ok) throw new Error(extractErrorMessage(body, 'No se pudo activar la cuenta.'));
      setState({ busy: false, done: body.mensaje, error: '' });
    } catch (err) {
      setState({ busy: false, done: '', error: err.message });
    }
  }

  return (
    <main className="grid min-h-screen place-items-center bg-page px-4 py-10">
      <section className="w-full max-w-md rounded-2xl border border-line bg-white p-6 shadow-card sm:p-8">
        <BrandMark className="h-10" />
        <p className="sr-only">Vincula</p>
        <h1 className="m-0 mt-3 font-display text-2xl font-bold text-ink">Activa tu cuenta</h1>
        {state.error && <p className="m-0 mt-4 rounded-xl border border-rose-200 bg-rose-50 px-4 py-3 text-sm font-semibold text-rose-700" role="alert">{state.error}</p>}
        {state.done ? (
          <p className="m-0 mt-4 rounded-xl bg-emerald-50 px-4 py-3 text-sm font-semibold text-emerald-800" role="status">{state.done}</p>
        ) : (
          token && (
            <>
              <p className="m-0 mt-2 text-sm leading-6 text-body-muted">Confirma solo si tú creaste esta cuenta en Vincula.</p>
              <button type="button" onClick={activate} disabled={state.busy} className="mt-4 cursor-pointer rounded-xl bg-green px-5 py-2.5 text-sm font-bold text-white hover:bg-green-dark disabled:opacity-50">
                {state.busy ? 'Activando…' : 'Activar mi cuenta'}
              </button>
            </>
          )
        )}
        <p className="mx-0 mb-0 mt-6 text-sm">
          <Link to="/login" className="font-semibold text-green-dark">Ir a iniciar sesión</Link>
        </p>
      </section>
    </main>
  );
}
