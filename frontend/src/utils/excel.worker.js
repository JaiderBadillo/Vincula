import * as exceljs from 'exceljs';
import { buildWorkbook } from './excelExport.js';

self.onmessage = async ({ data }) => {
  try {
    const buffer = await buildWorkbook(data, exceljs.default || exceljs).xlsx.writeBuffer();
    self.postMessage({ buffer });
  } catch (error) {
    self.postMessage({ error: String(error?.message || error) });
  }
};
