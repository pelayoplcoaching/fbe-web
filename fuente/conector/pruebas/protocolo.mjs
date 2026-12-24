// Habla con el conector ya construido (o con uno publicado: node pruebas/protocolo.mjs https://…/mcp) con el cliente oficial, como ChatGPT y Claude.
import { createServer } from 'node:http';
import { strict as si } from 'node:assert';
import { Client, StreamableHTTPClientTransport } from '@modelcontextprotocol/client';
let url = process.argv.find((x) => x.startsWith('http')), srv;
if (!url) {
  const { default: f } = await import('../funciones/mcp.mjs');
  srv = createServer(async (q, r) => {
    const t = []; for await (const c of q) t.push(c);
    const o = await f(new Request(`http://localhost${q.url}`, { method: q.method, headers: q.headers, ...(t.length ? { body: Buffer.concat(t) } : {}) }));
    r.writeHead(o.status, Object.fromEntries(o.headers)); r.end(Buffer.from(await o.arrayBuffer()));
  }); await new Promise((k) => srv.listen(0, k)); url = `http://localhost:${srv.address().port}/mcp`;
}
const c = new Client({ name: 'prueba-fbe', version: '1.0.0' }); await c.connect(new StreamableHTTPClientTransport(new URL(url)));
const { tools } = await c.listTools(); si.deepEqual(tools.map((t) => t.name).sort(), ['fetch', 'find_video_moment', 'list_recent', 'search']);
for (const t of tools) { si(t.title && t.description.length < 500 && t.outputSchema, t.name); si.deepEqual([t.annotations.readOnlyHint, t.annotations.destructiveHint, t.annotations.openWorldHint], [true, false, false]); }
const usa = async (name, args) => { const t0 = Date.now(), r = await c.callTool({ name, arguments: args }); const x = JSON.stringify(r.structuredContent ?? r.content); si(!/gmail\.com|FBE Esencial|pedir-plaza|tarifas/i.test(x), `${name}: sale algo que no debe`); if (r.structuredContent) si.deepEqual(JSON.parse(r.content[0].text), r.structuredContent); return { ...r, ms: Date.now() - t0, kb: x.length / 1000 }; };
const a = await usa('search', { query: '¿Puedo tomar creatina si tengo la creatinina alta?' }); si(a.structuredContent.results.length >= 3 && a.structuredContent.results.every((r) => /^https:\/\/(fuerzabasadaenevidencia\.com|www\.youtube\.com)\//.test(r.url)));
const b = await usa('fetch', { id: a.structuredContent.results[0].id }); si(b.structuredContent.text.length > 300 && b.structuredContent.metadata.notice);
const v = await usa('find_video_moment', { query: 'prueba de la silla' }); si(v.structuredContent.moments.length && v.structuredContent.moments.every((m) => /[?&]v=[\w-]{11}/.test(m.url)));
const l = await usa('list_recent', { type: 'video', limit: 3 }); si.equal(l.structuredContent.items.length, 3);
const n = await usa('search', { query: 'ashwagandha' }); si.equal(n.structuredContent.results.length, 0); si(/no ha publicado nada/.test(n.structuredContent.note));
const e = await usa('fetch', { id: 'no-existe' }); si(e.isError);
let mala = false; try { mala = (await c.callTool({ name: 'search', arguments: {} })).isError; } catch { mala = true; } si(mala, 'sin pregunta tiene que dar error');
const g = await fetch(url); si.equal(g.status, 405); const o = await fetch(url, { method: 'OPTIONS' }); si.equal(o.status, 204);
// como lo hacen los clientes de la version anterior del protocolo (JSON-RPC a pelo)
const viejo = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json, text/event-stream' }, body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'initialize', params: { protocolVersion: '2025-06-18', capabilities: {}, clientInfo: { name: 'x', version: '1' } } }) }), tv = await viejo.text(); si(viejo.ok && /protocolVersion/.test(tv), tv.slice(0, 200));
if (process.argv.includes('-v')) { console.log(tv.slice(0, 500)); console.log(JSON.stringify(a.structuredContent, null, 1).slice(0, 1800)); console.log(JSON.stringify(b.structuredContent, null, 1).slice(-900)); console.log(JSON.stringify(v.structuredContent.moments.slice(0, 2), null, 1)); console.log(l.structuredContent.items); }
console.log('protocolo: todo bien ·', [['buscar', a], ['leer', b], ['minuto', v], ['ultimo', l]].map(([k, x]) => `${k} ${x.ms} ms, ${x.kb.toFixed(1)} KB`).join(' · ')); await c.close(); srv?.close(); process.exit(0);
