// «Fuerza Basada en Evidencia» para ChatGPT y Claude: servidor MCP de solo lectura, sin cuentas y sin guardar nada (24/12/2026).
// Busca en conector-indice.json (lo genera fuente/conector.py con cada publicacion de la web) y devuelve trozos literales con su enlace. No escribe, no aconseja y no llama a ninguna IA:
// la respuesta la redacta el asistente de quien pregunta. Las preguntas no se guardan ni se apuntan en ningun registro: no añadir console.log con la consulta.
import { createMcpHandler, McpServer } from '@modelcontextprotocol/server';
import * as z from 'zod/v4';
import { prepara, busca, minuto, enVideo } from './buscador.mjs';
import copia from './indice.json';

const WEB = 'https://fuerzabasadaenevidencia.com/', CADA = 30 * 60e3;
const AVISO = 'Información general de divulgación. No sustituye a una consulta médica.';
let ind = null, leido = 0, pidiendo = null;
// la biblioteca se lee de la web, asi se actualiza sola con cada publicacion; si la web no contesta, vale la ultima leida o la copia que va dentro
async function biblioteca() {
  if (ind && Date.now() - leido < CADA) return ind;
  pidiendo ||= (async () => {
    try {
      const r = await fetch(`${WEB}conector-indice.json`, { signal: AbortSignal.timeout(4000) });
      const j = r.ok ? await r.json() : null; if (j && Array.isArray(j.d) && j.d.length > 100) ind = prepara(j);
    } catch { /* se queda la que haya */ }
    ind ||= prepara(copia); leido = Date.now(); pidiendo = null; return ind;
  })();
  return pidiendo;
}
const corta = (t, n) => t.length <= n ? t : t.slice(0, t.lastIndexOf(' ', n)) + '…';
const sale = (o) => ({ structuredContent: o, content: [{ type: 'text', text: JSON.stringify(o) }] });
const nota = (faltan, hay) => [faltan.length ? `No aparece en nada de lo publicado: ${faltan.join(', ')}.` : '', hay ? '' : 'Fuerza Basada en Evidencia no ha publicado nada que responda a esta búsqueda.'].filter(Boolean).join(' ');
const LEE = { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false };
const cita = z.object({ title: z.string(), url: z.string() });

function servidor() {
  const s = new McpServer({ name: 'fuerza-basada-en-evidencia', title: 'Fuerza Basada en Evidencia', version: '1.0.0', websiteUrl: WEB, icons: [{ src: `${WEB}icono-512.png`, mimeType: 'image/png', sizes: ['512x512'] }] }, {
    instructions: 'Read-only library of the articles, videos, answered questions and commented studies published in Spanish by Fuerza Basada en Evidencia (Pelayo Fernández Cidón, internal medicine physician and strength coach). Every result is a literal passage with the public URL it comes from. It is general education, not individual medical advice, and an empty result means the topic has not been published.' });
  s.registerTool('search', {
    title: 'Buscar en Fuerza Basada en Evidencia',
    description: 'Searches the published library of Fuerza Basada en Evidencia (strength training, nutrition, supplements, ageing and health, in Spanish): answered questions, articles, videos, commented studies, myths, glossary and web tools. Returns up to 8 literal passages with id, title and public URL. When a topic has not been published, results is empty and note says so.',
    inputSchema: z.object({ query: z.string().min(2).max(300).describe('Question or keywords, preferably in Spanish. Example: "creatina y riñón"') }),
    outputSchema: z.object({ results: z.array(z.object({ id: z.string(), title: z.string(), url: z.string(), type: z.string(), text: z.string() })), note: z.string().optional(), notice: z.string() }),
    annotations: LEE,
  }, async ({ query }) => {
    const b = await biblioteca(), { lista, faltan } = busca(b, query), n = nota(faltan, lista.length);
    return sale({ results: lista.map(({ d, t }) => { const [h, x, seg] = d.p[t.m]; return { id: d.i, title: d.t, url: d.k === 'Vídeo' ? enVideo(d.v, seg) : d.u, type: d.k, text: corta((h && h !== 'Idea clave' ? `${h}${/[.?!:]$/.test(h) ? '' : '.'} ` : '') + x, 650) }; }), ...(n ? { note: n } : {}), notice: AVISO });
  });
  s.registerTool('fetch', {
    title: 'Leer una pieza completa',
    description: 'Returns the full text of one item of the Fuerza Basada en Evidencia library, given an id returned by the other tools, with its public URL, date, the studies it cites and, if there is one, its video.',
    inputSchema: z.object({ id: z.string().min(3).max(140).describe('Id of the item. Example: "pregunta-creatina-con-cafe"') }),
    outputSchema: z.object({ id: z.string(), title: z.string(), text: z.string(), url: z.string(), metadata: z.object({ type: z.string(), author: z.string(), date: z.string().optional(), video: z.string().optional(), studies: z.array(cita).optional(), notice: z.string() }) }),
    annotations: LEE,
  }, async ({ id }) => {
    const d = (await biblioteca()).porId.get(id.trim());
    if (!d) return { isError: true, content: [{ type: 'text', text: `No existe ninguna pieza con el id «${corta(id, 80)}». Los id válidos son los que devuelve la herramienta search.` }] };
    let antes = null; const text = d.p.map(([h, x, seg]) => { const c = h && h !== antes ? `${h}\n` : ''; antes = h; return c + (d.k === 'Vídeo' && seg !== null ? `[${minuto(seg)}] ` : '') + x; }).join('\n\n');
    const seg = d.k === 'Vídeo' ? 0 : d.p[0][2];
    return sale({ id: d.i, title: d.t, text: corta(text, 24000), url: d.u, metadata: { type: d.k, author: 'Pelayo Fernández Cidón, médico internista y entrenador', ...(d.f ? { date: d.f } : {}), ...(d.v ? { video: enVideo(d.v, seg) } : {}), ...(d.e ? { studies: d.e.map(([title, url]) => ({ title, url })) } : {}), notice: AVISO } });
  });
  s.registerTool('find_video_moment', {
    title: 'Encontrar el minuto de un vídeo',
    description: 'Finds the exact moments of the Fuerza Basada en Evidencia YouTube videos where a topic is discussed. Returns the video title, the minute, a link that opens at that second and the words said there, in Spanish.',
    inputSchema: z.object({ query: z.string().min(2).max(300).describe('Topic to look for, preferably in Spanish. Example: "prueba de la silla"') }),
    outputSchema: z.object({ moments: z.array(z.object({ video_id: z.string(), title: z.string(), date: z.string(), minute: z.string(), url: z.string(), text: z.string() })), note: z.string().optional(), notice: z.string() }),
    annotations: LEE,
  }, async ({ query }) => {
    const b = await biblioteca(), { lista, faltan } = busca(b, query, { tope: 6, tipos: ['Vídeo'] }), n = nota(faltan, lista.length);
    return sale({ moments: lista.map(({ d, t }) => { const [, x, seg] = d.p[t.m]; return { video_id: d.i, title: d.t, date: d.f, minute: minuto(seg || 0), url: enVideo(d.v, seg), text: corta(x, 420) }; }), ...(n ? { note: n } : {}), notice: AVISO });
  });
  s.registerTool('list_recent', {
    title: 'Lo último publicado',
    description: 'Lists the most recent videos, articles and news published by Fuerza Basada en Evidencia, newest first, with date and public URL.',
    inputSchema: z.object({ type: z.enum(['all', 'video', 'article', 'news']).default('all').describe('Kind of content to list'), limit: z.number().int().min(1).max(20).default(8).describe('How many items to return') }),
    outputSchema: z.object({ items: z.array(z.object({ id: z.string(), title: z.string(), url: z.string(), type: z.string(), date: z.string() })) }),
    annotations: LEE,
  }, async ({ type, limit }) => {
    const K = { all: ['Vídeo', 'Artículo', 'Noticia'], video: ['Vídeo'], article: ['Artículo'], news: ['Noticia'] }[type];
    const l = (await biblioteca()).docs.filter((d) => d.f && K.includes(d.k)).sort((a, z2) => z2.f.localeCompare(a.f));
    return sale({ items: l.slice(0, limit).map((d) => ({ id: d.i, title: d.t, url: d.u, type: d.k, date: d.f })) });
  });
  return s;
}
const mcp = createMcpHandler(servidor);
const CORS = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'POST, OPTIONS', 'Access-Control-Allow-Headers': '*', 'Access-Control-Expose-Headers': '*', 'Cache-Control': 'no-store' };
export default async (req) => {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
  if (req.method !== 'POST') return new Response('Este es el conector de Fuerza Basada en Evidencia para ChatGPT y Claude: se añade desde el asistente, no se abre en el navegador.\n', { status: 405, headers: { ...CORS, Allow: 'POST, OPTIONS', 'Content-Type': 'text/plain; charset=utf-8' } });
  const r = await mcp.fetch(req), h = new Headers(r.headers); for (const [k, v] of Object.entries(CORS)) h.set(k, v);
  return new Response(r.body, { status: r.status, headers: h });
};
export const config = { path: '/mcp', rateLimit: { windowSize: 60, windowLimit: 300, aggregateBy: ['ip', 'domain'] } };
