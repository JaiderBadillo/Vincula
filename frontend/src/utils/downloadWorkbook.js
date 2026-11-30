/** Descarga del Excel: el archivo se arma en un hilo aparte para no congelar la pantalla (RF-015). */
import { exportFilename, plainSpec } from './excelExport.js';

const XLSX_MIME = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet';

// Excel no admite WebP: el logo se pasa a PNG. Si no se puede leer, el membrete sale sin él.
async function logoAsPng(source) {
  try {
    const image = new Image();
    image.crossOrigin = 'anonymous';
    image.src = source;
    await image.decode();
    const scale = Math.min(1, 56 / image.naturalHeight, 220 / image.naturalWidth);
    const width = Math.max(1, Math.round(image.naturalWidth * scale));
    const height = Math.max(1, Math.round(image.naturalHeight * scale));
    const canvas = document.createElement('canvas');
    canvas.width = width * 2; // el doble de píxeles: nítido al imprimir
    canvas.height = height * 2;
    canvas.getContext('2d').drawImage(image, 0, 0, canvas.width, canvas.height);
    return { base64: canvas.toDataURL('image/png'), width, height };
  } catch {
    return null;
  }
}

function buildInWorker(spec) {
  return new Promise((resolve, reject) => {
    const worker = new Worker(new URL('./excel.worker.js', import.meta.url), { type: 'module' });
    const finish = (done, value) => {
      worker.terminate();
      done(value);
    };
    worker.onmessage = ({ data }) => (data.error ? finish(reject, new Error(data.error)) : finish(resolve, data.buffer));
    worker.onerror = (event) => finish(reject, new Error(event.message || 'No se pudo iniciar la generación del Excel.'));
    worker.postMessage(spec);
  });
}

export async function downloadWorkbook(spec) {
  const letterhead = spec.letterhead && { ...spec.letterhead, logo: spec.letterhead.logo ? await logoAsPng(spec.letterhead.logo) : null };
  const buffer = await buildInWorker(plainSpec({ date: new Date(), ...spec, letterhead }));
  const url = URL.createObjectURL(new Blob([buffer], { type: XLSX_MIME }));
  const link = document.createElement('a');
  link.href = url;
  link.download = spec.filename || exportFilename(spec.title);
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
