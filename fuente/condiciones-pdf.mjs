// condiciones.pdf (8/12/2026): las condiciones de contratación en PDF, para adjuntarlas al correo de confirmación de la
// reserva de FBE Esencial (soporte duradero: art. 98.7 TRLGDCU y art. 28 LSSI). Sale de condiciones.html con los estilos
// de impresión de la web. Lo lanza generar.sh después de og.mjs.
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'fs';
import path from 'path';
const raiz = path.resolve(process.env.FBE_SAL || '..');
const html = path.join(raiz, 'condiciones.html');
if (!fs.existsSync(html)) { console.log('condiciones.pdf: no hay condiciones.html'); process.exit(0); }
const b = await chromium.launch();
const p = await b.newPage();
await p.goto('file://' + html, { waitUntil: 'load' });
await p.evaluate(() => document.fonts.ready);
await p.emulateMedia({ media: 'print', colorScheme: 'light' });
await p.addStyleTag({ content: '.cab, .tabs, .fijo, .pie, footer, .compartir-b, .fav-b, .aviso-app, .marca-agua, .anillos, .indice-p, .miga { display: none !important; } .hero { min-height: 0 !important; padding: 0 0 1rem !important; background: none !important; color: #151423 !important; border-radius: 0 !important; } .hero h1, .hero .sub { color: #151423 !important; } .sube { opacity: 1 !important; transform: none !important; translate: none !important; }' });
await p.pdf({ path: path.join(raiz, 'condiciones.pdf'), format: 'A4', margin: { top: '18mm', bottom: '18mm', left: '16mm', right: '16mm' }, printBackground: false,
  displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#666">Condiciones de contratación · Fuerza Basada en Evidencia · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' });
await b.close();
// C14: copia fechada de cada versión publicada (no se sobrescribe nunca: es la que aceptaron quienes contrataron con ella)
const ver = (fs.readFileSync(html, 'utf8').match(/<meta name="fbe-cond" content="([^"]+)">/) || [])[1];
if (ver && /^\d{4}-\d{2}-\d{2}$/.test(ver)) {
  const fv = path.join(raiz, `condiciones-${ver}.pdf`);
  if (!fs.existsSync(fv)) { fs.copyFileSync(path.join(raiz, 'condiciones.pdf'), fv); console.log('copia fechada: ' + path.basename(fv)); }
}
console.log('condiciones.pdf: ' + Math.round(fs.statSync(path.join(raiz, 'condiciones.pdf')).size / 1024) + ' KB');
