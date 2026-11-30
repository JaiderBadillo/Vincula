// Tiempo de generar un informe pesado (no es una prueba): node tests/medir-excel.mjs
import ExcelJS from 'exceljs';
import { buildWorkbook } from '../src/utils/excelExport.js';

for (const rows of [500, 5000, 20000]) {
  const columns = Array.from({ length: 9 }, (_, i) => ({ header: `Columna ${i + 1}`, key: `c${i}`, ...(i % 3 === 0 ? { format: 'int' } : {}) }));
  const data = Array.from({ length: rows }, (_, r) => Object.fromEntries(columns.map((c, i) => [c.key, i % 3 === 0 ? r : `Dato sintético ${r}-${i}`])));
  const started = performance.now();
  const workbook = buildWorkbook({ title: 'Carga', sheets: [{ name: 'Datos', title: 'Carga', tables: [{ columns, rows: data }] }] }, ExcelJS);
  const built = performance.now();
  const buffer = await workbook.xlsx.writeBuffer();
  console.log(JSON.stringify({ filas: rows, construir_ms: Math.round(built - started), escribir_ms: Math.round(performance.now() - built), kb: Math.round(buffer.byteLength / 1024) }));
}
