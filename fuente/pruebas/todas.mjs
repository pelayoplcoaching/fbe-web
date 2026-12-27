// Ejecuta todas las pruebas y resume. Uso: node fuente/pruebas/todas.mjs [rapidas]
import { spawnSync } from 'child_process'; import path from 'path'; import { fileURLToPath } from 'url';
const dir = path.dirname(fileURLToPath(import.meta.url));
const LISTA = [
  ['calculadoras-1.mjs', 'Cinco primeras calculadoras'], ['calculadoras-1-extra.mjs', 'Mejoras de las cinco primeras'], ['calculadoras-2.mjs', 'Segunda tanda de calculadoras'],
  ['calculadoras-3.mjs', 'OMS, cintura/altura, prensión y ajustes'], ['diez-mejoras.mjs', 'Calorías, test de mitos, plan, Mis resultados'], ['buscador.mjs', 'Buscador: frases, erratas y dentro de los vídeos'], ['extras.mjs', 'Buscador, glosario, archivo, Mis resultados, sin conexión'],
  ['mitos.mjs', 'Mitos'], ['articulos-video.mjs', 'Artículos de vídeo'], ['mapa.mjs', 'Mapa de la evidencia'], ['cuerpo.mjs', 'Tu cuerpo, por partes'], ['preguntas.mjs', 'Preguntas y enlaces cruzados'], ['graficas.mjs', 'Gráficas de los estudios en los artículos'], ['animaciones.mjs', 'Animaciones'], ['revista.mjs', 'Archivo de la Revisión'], ['guias.mjs', 'Guías gratuitas'], ['guias-gratis.mjs', 'Guías gratuitas, juntas'], ['ingles.mjs', 'Página en inglés'], ['prensa.mjs', 'Para la prensa'], ['ano.mjs', 'Tu año en FBE'], ['silla-camara.mjs', 'La silla, con la cámara'], ['hojas-y-sensores.mjs', 'Hojas para imprimir, curva, recordatorio y balanceo'], ['resaltado.mjs', 'Resaltado y letras del glosario'], ['secciones.mjs', 'Secciones nuevas'], ['enlaces.mjs', 'Enlaces, anclas, imágenes y sitemap'], ['menu.mjs', 'Menú con desplegables'], ['cabecera.mjs', 'Barra de arriba a todos los anchos'], ['herramientas-hub.mjs', 'Herramientas por objetivo'], ['siguiente.mjs', '¿Y ahora qué? bajo cada resultado'], ['fuentes.mjs', 'Fuentes comprobadas'], ['autoria.mjs', 'Firma y Cómo trabajo la evidencia'], ['temas.mjs', 'Páginas de tema'], ['n404.mjs', '404 con sugerencias'], ['evolucion.mjs', 'Mi evolución e informe para el médico'], ['chequeo.mjs', 'Chequeo de 10 minutos'], ['compartir.mjs', 'Compartir resultado (imagen)'], ['recetas.mjs', 'Recetas con proteína'], ['boletin-cta.mjs', 'El boletín, por tema'], ['datos.mjs', 'Datos estructurados'], ['videos.mjs', 'Vídeos en cuadrícula'], ['calculadoras-4.mjs', 'Temporizador, semana activa, pasos, tensión y equilibrio'], ['app.mjs', 'La web como app'], ['esencial.mjs', 'FBE Esencial: reserva y estados de la página'], ['analisis.mjs', 'Lo del análisis del 8/12 (confirmación, artículos, recetas, portada)'], ['condiciones.mjs', 'Condiciones de contratación y correo de la reserva'], ['tiendas.mjs', 'Botón del App Store'],
  ['fuerza45.mjs', 'Fuerza a partir de los 45: cada nota, su punto de partida'],
  ['foto-espana.mjs', 'Radiografía de la fuerza en España: cifras y gráficas'],
  ['noticias.mjs', '10 buenas noticias de 2026: cifras, cautelas y gráficas'],
  ['baraja.mjs', 'La baraja FBE: cartas, reparto y juego'],
  ['pegatinas.mjs', 'Pegatinas del lobo: buscar, guardar y compartir'],
  ['recomienda.mjs', 'Recomienda FBE Esencial: códigos, cuentas y página oculta'], ['curso.mjs', 'Curso para sanitarios, oculto'], ['curso45.mjs', 'Curso «Pasa la ITV», oculto'],
  ['padres.mjs', 'Entrena con tus padres: el enlace y la sesion entera'],
  ['gran-silla.mjs', 'La gran prueba de la silla: resultado, datos que viajan y album'],
  ['febrero.mjs', 'Febrero de 28 dias: calendario, sesiones y marcas'],
  ['conector.mjs', 'El conector para ChatGPT y Claude: biblioteca, página y privacidad'],
  ['piezas.mjs', 'Piezas iguales: redondeos'],
  ['estrecho.mjs', 'Móviles de 320 px: nada ensancha la página'],
  ['portada-corta.mjs', 'Portada corta y «La app por dentro»'],
  ['anadidos.mjs', 'Medios, avisos, mapa en móvil, gracias y hoja de piezas'],
  ['video-bucle.mjs', 'Vídeo en bucle de la app en «La app por dentro»'],
  ['desbordes.mjs', 'Nada se sale de la pantalla (todas las páginas)'], ['cajas.mjs', 'Nada se sale de su tarjeta (todas las páginas)'], ['accesibilidad.mjs', 'Accesibilidad (axe)'],
];
const rapidas = process.argv[2] === 'rapidas'; let mal = 0;
for (const [f, t] of LISTA) {
  if (rapidas && ['desbordes.mjs', 'cajas.mjs', 'accesibilidad.mjs'].includes(f)) continue;
  const ini = Date.now(); const r = spawnSync(process.execPath, [path.join(dir, f)], { encoding: 'utf8', timeout: 45 * 60 * 1000, env: { ...process.env, FBE_SIN_FOTOS: '1' } });
  const sal = (r.stdout || '') + (r.stderr || ''); const fin = sal.trim().split('\n').pop();
  const bien = /todo correcto|sin problemas|nada se sale|rotos: 0/.test(sal) && !/FALLOS|PROBLEMA|salen: \d|con problemas/.test(fin) && r.status === 0;
  if (!bien) mal++;
  console.log(`${bien ? '✔' : '✘'} ${t} (${Math.round((Date.now() - ini) / 1000)} s)${bien ? '' : '\n' + sal.split('\n').filter(l => /✘|FALLOS|PROBLEMA|Error|salen/.test(l)).slice(0, 12).join('\n')}`);
}
console.log(mal ? `\n${mal} pruebas con fallos` : '\nTodas las pruebas pasan'); process.exit(mal ? 1 : 0);
