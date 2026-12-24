# «FBE en ChatGPT y Claude» (24/12/2026): conector-indice.json, la biblioteca que busca el conector (conector/, un servidor MCP de solo lectura).
# Encargo de Pelayo (24/12, 11:34): «FBE dentro de ChatGPT y Claude: contesta solo con tu contenido, y la IA la paga quien pregunta».
# Es lo que ya esta publicado en la web y en los videos, partido en trozos: nada nuevo. Lo ejecuta interior.py despues de ia.py (usa PREG, MITOS, MAPA, ART, NOT, GLOS, HERR_MAS, VIDS, EN_MIN y DICHO).
# No entra nada comercial ni personal: ni asesoria, ni precios, ni FBE Esencial, ni Pauta Activa. Es a proposito: los dos directorios no admiten complementos publicitarios y ChatGPT retira los que
# ofrecen atencion medica o tratan datos de salud.
# Formato: {"f": fecha, "d": [documento...]}; documento = {i: id, k: tipo, t: titulo, u: direccion, f: fecha, v: id del video, e: [[cita, direccion]...], p: [[titulo del trozo, texto, segundo del video o null]...]}
_CO_NO = re.compile(r'\basesor[ií]a|FBE Esencial|esencial\.html|pedir-plaza|programas\.html|tarifas\.html|puesta-a-punto\.html|FBE Equipo', re.I)
def _co_txt(x):  # markdown de los articulos o HTML -> texto llano
    x = re.sub(r'\{\{[^}]*\}\}', '', x); x = re.sub(r'\{(\d+:\d\d)\}', r'(min \1 del vídeo)', x)
    x = re.sub(r'\[([^\]]+)\]\((https?://(?:dx\.)?doi\.org/[^)]+)\)', r'\2', x); x = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', x)
    x = re.sub(r'<(script|style|svg)\b.*?</\1>', ' ', x, flags=re.S); x = re.sub(r'</(p|li|h\d|div|dt|dd|tr|figcaption|small)>|<br ?/?>', '\n', x); x = _html.unescape(re.sub(r'<[^>]+>', '', x))
    x = re.sub(r'\*\*(.+?)\*\*', r'\1', x); x = re.sub(r'(?m)^> ?', '', x); x = re.sub(r'[ \t ]+', ' ', x); return re.sub(r'\n\s*\n+', '\n', x).strip()
def _co_junta(h): h = re.sub(r'</t[dh]>\s*(?=<t[dh]\b)', ' · ', re.sub(r'<a class="ancla".*?</a>', '', h, flags=re.S)); return re.sub(r'([^\s.:;,!?>])((?:</(?:b|strong|span|small|cite|a)>)+)\s*(?=<(?:b|strong|span|small|cite|i|p|div)\b)', r'\1. \2', h)  # <b>Rotulo</b><span>texto</span> -> «Rotulo. texto»
def _co_parte(t, tope=1300):  # trozos de hasta 1.300 caracteres, sin cortar parrafos
    out, a = [], ''
    for l in t.split('\n'):
        if a and len(a) + len(l) > tope: out.append(a.strip()); a = ''
        a += l + '\n'
    return out + ([a.strip()] if a.strip() else [])
def _co_md(md, tit):  # por apartados
    P = []; sec = re.split(r'(?m)^##\s+(.+)$', md); L = [('', sec[0])] + list(zip(sec[1::2], sec[2::2]))
    for h, c in L:
        h = _co_txt(h); h = re.sub(r'\s*\(min \d+:\d\d del vídeo\)', '', h)
        P += [[h, x, None] for x in _co_parte(_co_txt(c)) if len(x) > 30]
    return P
def _co_doi(t): return list(dict.fromkeys(re.findall(r'https?://(?:dx\.)?doi\.org/[^\s)\]»]+', t)))
_co_est = {_ma_norm(e['url']): e for e in MAPA}
def _co_e(urls): return [[_co_est[_ma_norm(u)]['q'], u] for u in urls if _ma_norm(u) in _co_est][:6]
def _co_no(t): return [[c.strip('*. '), u] for c, u in re.findall(r'(?m)^(\*\*.+\*\*)\n+\[[^\]]*\]\((https?://[^\s]+)\)$', t)][:4]  # la cita en negrita y, debajo, su enlace
_CO = []
def _co_pon(i, k, t, u, P, f='', v='', e=()):
    P = [[h, x, s] for h, x, s in P if x and not _CO_NO.search(h + x)]
    if P and not _CO_NO.search(t + ' ' + u): _CO.append({'i': i, 'k': k, 't': _co_txt(t), 'u': u if u.startswith('http') else WEB + re.sub(r'\.html(?=#|$)', '', u), **({'f': f} if f else {}), **({'v': v} if v else {}), **({'e': [list(x) for x in e]} if e else {}), 'p': P})
for p in PREG:
    _co_pon('pregunta-' + p['s'], 'Pregunta', p['p'], p['arch'], [['', p['c'] + '\n' + '\n'.join(_co_txt(x) for x in p['r']) + (f'\nOjo: {_co_txt(p["l"])}' if p['l'] else ''), p['v'][1] if p['v'] else None]], PR_PUB, p['v'][0] if p['v'] else '', [[c, 'https://doi.org/' + d if d.startswith('10.') else d] for d, c in p['f']])
for m in MITOS: _co_pon('mito-' + m[0], 'Mito', m[2], f'mitos.html#{m[0]}', [['', f'{m[4] or MITO_VER[m[3]]}. {_co_txt(m[6])}\nFuente: {_co_txt(m[7])}', None]])
for a in ART: _co_pon(('video-' if a['es_vid'] else 'articulo-') + a['slug'], 'Artículo', a['titulo'], a['arch'], _co_md(a['cuerpo'], a['titulo']), a['fecha'], a.get('video', ''), _co_e(_co_doi(a['cuerpo'])))
for x in NOT: _co_pon('noticia-' + x['slug'], 'Noticia', x['titulo'], x['arch'], [['', x['desc'] + '\n' + '\n'.join(f'{a}: {_co_txt(b)}' for a, b in x['ficha']), None]] + _co_md(x['cuerpo'], x['titulo']), _NOF, '', _co_no(x['cuerpo']))
for e in MAPA: _co_pon('estudio-' + e['id'][2:], 'Estudio', e['preg'], f'mapa-evidencia.html#{e["id"]}', [['', f'{_co_txt(e["res"])}\nLa letra pequeña: {_co_txt(e["ojo"])}', None]], '', '', [[e['q'], e['url']]])
for g in GLOS: _co_pon('glosario-' + g[0], 'Glosario', g[1], f'glosario.html#{g[0]}', [['', _co_txt(g[3]), None]])
for u, _s, _i, t, d in HERR_MAS:
    if 'pauta-activa' not in u: _co_pon('herramienta-' + u[:-5], 'Herramienta', t, u, [['', _co_txt(d) + ' Es una herramienta gratuita de la web, sin registro: lo que se escribe en ella no sale del navegador.', None]])
for v in VIDS:  # lo que digo en cada video: las ideas clave y la transcripcion, en ventanas de un minuto
    P = [['Idea clave', x, s] for s, _m, x in EN_MIN.get(v['id'], [])]; a, t0 = '', 0
    for s, fr in DICHO.get(v['id'], []):
        if a and (s - t0 >= 60 or len(a) > 1200): P.append(['', a.strip(), t0]); a = ''
        if re.search(r'suscr[ií]b', fr, re.I): continue  # «suscríbete si te ha gustado»: aqui no pinta nada
        if not a: t0 = s
        a += fr + ' '
    if a.strip(): P.append(['', a.strip(), t0])
    _co_pon('youtube-' + v['id'], 'Vídeo', v['t'], 'https://www.youtube.com/watch?v=' + v['id'], P, v['f'], v['id'])
for u in ['fuerza-45.html', 'fuerza-espana.html', 'evidencia.html', 'baraja.html', 'entrena-con-tus-padres.html']:  # paginas con texto propio; las de tema y las listas no, que solo enlazan a lo demas
    h = open(f'{SAL}/{u}', encoding='utf-8').read(); t = _co_txt(re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S).group(1)).rstrip('.'); m = re.search(r'<main[^>]*>(.*?)</main>', h, re.S).group(1); P = []
    m = re.sub(r'<section class="bol-cta-s.*?</section>|<section[^>]*id="jugar".*?</section>', '', m, flags=re.S)
    for s in re.split(r'(?=<section\b|<h2\b)', m):
        if re.search(r'class="art-cierre|name="f45|type="radio"', s): continue
        q = re.search(r'<h2[^>]*>(.*?)</h2>', s, re.S); s2 = re.sub(r'<button\b.*?</button>|<nav\b.*?</nav>|<form\b.*?</form>|<div class="tool-res".*?</div></div>|<ul class="(?:vid-rej|sec-enl).*?</ul>|<p class="sec-enl.*?</p>|<aside\b.*?</aside>|<h2[^>]*>.*?</h2>', ' ', s, flags=re.S)
        P += [[_co_txt(q.group(1)).rstrip('# ') if q else '', x, None] for x in _co_parte(_co_txt(_co_junta(s2))) if len(x) > 80]
    _co_pon('pagina-' + u[:-5], 'Página', t, u, P, FECHAS.get(u, ''))
assert len({d['i'] for d in _CO}) == len(_CO), 'conector: identificadores repetidos'
_cj = json.dumps({'f': max(d.get('f', '') for d in _CO), 'd': _CO}, ensure_ascii=False, separators=(',', ':')); assert not _CO_NO.search(_cj), 'conector: no entra nada comercial'
open(f'{SAL}/conector-indice.json', 'w', encoding='utf-8').write(_cj)
from collections import Counter as _cC
print('conector:', len(_CO), 'documentos,', sum(len(d['p']) for d in _CO), 'trozos,', round(len(_cj.encode()) / 1024), 'KB', dict(_cC(d['k'] for d in _CO)))
