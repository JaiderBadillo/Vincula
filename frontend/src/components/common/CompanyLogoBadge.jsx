import { useEffect, useState } from 'react';

const API_BASE_URL = import.meta.env?.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';
const API_ORIGIN = API_BASE_URL.replace(/\/api\/v1\/?$/, '');

export function resolveApiMediaUrl(url) {
  if (!url || typeof url !== 'string') return null;
  if (/^(https?:|data:|blob:)/i.test(url)) return url;
  if (url.startsWith('/api/')) return `${API_ORIGIN}${url}`;
  return url;
}

/** Logo de la empresa; sin logo (o si no carga), sus tres primeras letras. */
export default function CompanyLogoBadge({
  item,
  sizeClass = 'size-9',
  roundedClass = 'rounded-xl',
  borderClass = 'border border-line',
  className = 'text-xs font-bold shadow-2xs',
  fallbackClass,
}) {
  const [failed, setFailed] = useState(false);
  const logoSrc = resolveApiMediaUrl(item?.companyLogo);
  const name = item?.companyName || item?.company || '';
  const shortCode = (item?.companyShort || name || 'EM').slice(0, 3).toUpperCase();

  useEffect(() => {
    setFailed(false);
  }, [logoSrc]);

  if (logoSrc && !failed) {
    return (
      <span className={`grid ${sizeClass} shrink-0 place-items-center overflow-hidden ${roundedClass} bg-white p-1 ${borderClass} ${className}`}>
        <img
          src={logoSrc}
          alt={name ? `Logo de ${name}` : 'Logo de empresa'}
          className="size-full object-contain"
          onError={() => setFailed(true)}
        />
      </span>
    );
  }

  return (
    <span className={`grid ${sizeClass} shrink-0 place-items-center ${roundedClass} font-display ${borderClass} ${className} ${fallbackClass || item?.companyLogoBg || 'bg-ink text-white'}`}>
      {shortCode}
    </span>
  );
}
