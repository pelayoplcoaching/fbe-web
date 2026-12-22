# Mapa de la evidencia (21/12/2026): mapa-evidencia.html. Una burbuja por estudio citado en los artículos y los vídeos, por
# temas; el color y la letra dicen el tipo de estudio y el tamaño, a cuánta gente miró. Al pulsar, su ficha: la pregunta, qué
# salió y la letra pequeña. Datos en mapa.txt (leer su cabecera). Lo ejecuta interior.py después de articulos.py, porque
# «Lo cuento en» se calcula buscando el DOI o el PMID de cada estudio en articulos/*.md. Un estudio nuevo en un artículo sin su
# línea en mapa.txt hace que el generador avise.
import math as _mm, urllib.parse as _mu
MAPA_T = [('fuerza', 'Fuerza y músculo'), ('envejecer', 'Envejecer con fuerza'), ('corazon', 'Corazón y tensión'), ('cardio', 'Caminar y moverse'),
          ('azucar', 'Azúcar, peso y grasa'), ('nutricion', 'Proteína y suplementos'), ('habitos', 'Sueño, café y alcohol'), ('salud', 'Analíticas, calor y cabeza')]
_MA_FUERA = set()  # citas de los artículos que no van en el mapa a propósito
MAPA_K = {'meta': ('M', 'Metaanálisis'), 'ensayo': ('E', 'Ensayo o experimento'), 'obs': ('O', 'Observación'), 'guia': ('G', 'Guía o consenso'), 'rev': ('R', 'Revisión')}
def _ma_norm(u): return _mu.unquote(u).lower().rstrip('/')
MAPA = []
# las preguntas (preguntas.txt) también citan estudios: slug, pregunta y sus DOI
_MA_PR = []
for _l in open('preguntas.txt', encoding='utf-8'):
    if _l.startswith('@@'): _MA_PR.append({'arch': 'pregunta-' + _l[2:].partition('|')[0].strip() + '.html', 'titulo': '', 'd': set()})
    elif _l.startswith('p: '): _MA_PR[-1]['titulo'] = _l[3:].strip()
    elif _l.startswith('f: '): _MA_PR[-1]['d'].add(_ma_norm(_l[3:].partition(' | ')[0].strip()))
for _l in open('mapa.txt', encoding='utf-8'):
    if _l.startswith('#') or not _l.strip(): continue
    _c = [x.strip() for x in _l.split('|')]
    assert len(_c) == 8 and _c[2] in dict(MAPA_T) and _c[3] in MAPA_K, f'mapa.txt: línea mal escrita: {_l[:90]}'
    MAPA.append(dict(zip(('ref', 'q', 'tema', 'k', 'n', 'preg', 'res', 'ojo'), _c)))
for _e in MAPA:
    _e['id'] = 'e-' + re.sub(r'[^a-z0-9]+', '-', _e['ref'].lower()).strip('-')[-28:].strip('-')
    _pm = _e['ref'][5:] if _e['ref'].startswith('pmid:') else ''
    _e['url'] = f'https://pubmed.ncbi.nlm.nih.gov/{_pm}/' if _pm else 'https://doi.org/' + _mu.quote(_e['ref'], safe='/.-')
    _e['de'] = [a for a in ART if (f'pubmed.ncbi.nlm.nih.gov/{_pm}' in a['cuerpo'] if _pm else ('doi.org/' + _ma_norm(_e['ref'])) in _ma_norm(a['cuerpo']))] + [p for p in _MA_PR if _ma_norm(_e['ref']) in p['d']]
    _e['n'] = int(_e['n']) if _e['n'] else 0
assert len({e['id'] for e in MAPA}) == len(MAPA), 'mapa.txt: dos estudios con el mismo identificador'
_MA_REF = {_ma_norm(e['ref'][5:] if e['ref'].startswith('pmid:') else e['ref']) for e in MAPA}
for _a in ART:
    for _u in re.findall(r'\]\(https?://(?:doi\.org/|pubmed\.ncbi\.nlm\.nih\.gov/)([^\s)]+)\)', _a['cuerpo']):
        if _ma_norm(_u) not in _MA_REF and _ma_norm(_u) not in _MA_FUERA: print(f'AVISO mapa: {_a["arch"]} cita {_u} y no está en mapa.txt', file=__import__('sys').stderr)
for _p in _MA_PR:
    for _u in _p['d']:
        if _u not in _MA_REF: print(f'AVISO mapa: {_p["arch"]} cita {_u} y no está en mapa.txt', file=__import__('sys').stderr)
def _ma_n(n): return f'{n:,}'.replace(',', '.') + (' persona' if n == 1 else ' personas')
def _ma_px(n): return 34 if not n else round(24 + 8.6 * max(0, _mm.log10(n) - .7))
def _ma_bola(e):
    l, t = MAPA_K[e['k']]
    return (f'<li><button type="button" class="me-b t-{e["k"]}{"" if e["n"] else " me-sn"}" data-e="{e["id"]}" data-k="{e["k"]}" style="--d:{_ma_px(e["n"])}px" aria-expanded="false" '
            f'aria-label="{_html.escape(e["preg"])} {_html.escape(e["q"])}, {t.lower()}{", " + _ma_n(e["n"]) if e["n"] else ""}"><span aria-hidden="true">{l}</span></button></li>')
def _ma_ficha(e):
    l, t = MAPA_K[e['k']]
    de = ''.join(f'<a href="{a["arch"]}">{_html.escape(a.get("corto") or a["titulo"])}</a>' for a in e['de'][:3])
    return (f'<article class="me-f t-{e["k"]}" id="{e["id"]}" data-k="{e["k"]}"><p class="me-k"><span>{t}</span>{f"<b>{_ma_n(e["n"])}</b>" if e["n"] else ""}</p>'
            f'<h3>{_html.escape(e["preg"])}</h3><p class="me-r">{_html.escape(e["res"])}</p><p class="me-o"><b>Ojo</b> {_html.escape(e["ojo"])}</p>'
            f'<p class="me-u"><a href="{e["url"]}" target="_blank" rel="noopener">{_html.escape(e["q"])}</a>{f"<span>Lo cuento en</span>{de}" if de else ""}</p></article>')
_MA_J = {t: sorted((e for e in MAPA if e['tema'] == t), key=lambda e: -e['n']) for t, _ in MAPA_T}
_MA_P = sum(e['n'] for e in MAPA)
_MA_C = {k: sum(e['k'] == k for e in MAPA) for k in MAPA_K}
MAPA_JS = r"""(function(){var M=document.getElementById('me-mapa');if(!M)return;var F=document.getElementById('me-f'),k='';
function abre(b){var ya=b.getAttribute('aria-expanded')==='true';[].forEach.call(M.querySelectorAll('.me-b[aria-expanded="true"]'),function(x){x.setAttribute('aria-expanded','false')});var v=M.querySelector('.me-aqui');if(v)v.remove();if(ya)return;
 var a=document.getElementById(b.dataset.e);if(!a)return;var c=a.cloneNode(true);c.removeAttribute('id');c.className+=' me-aqui';b.setAttribute('aria-expanded','true');b.closest('.me-t').appendChild(c);var r=c.getBoundingClientRect();if(r.bottom>innerHeight-90)c.scrollIntoView({block:'nearest',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches||document.documentElement.classList.contains('quieto')?'auto':'smooth'})}
M.addEventListener('click',function(e){var b=e.target.closest('.me-b');if(b)abre(b)});
F.addEventListener('click',function(e){var b=e.target.closest('button[data-k]');if(!b)return;k=b.dataset.k;[].forEach.call(F.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',String(x===b))});
 [].forEach.call(document.querySelectorAll('.me-b,.me-f'),function(x){var ok=!k||x.dataset.k===k;if(x.classList.contains('me-b'))x.classList.toggle('me-no',!ok);else if(!x.classList.contains('me-aqui'))x.hidden=!ok});
 [].forEach.call(document.querySelectorAll('.me-g'),function(g){g.hidden=!g.querySelector('.me-f:not([hidden])')})});
var h=location.hash.slice(1),b0=h&&M.querySelector('.me-b[data-e="'+h.replace(/[^\w-]/g,'')+'"]');if(b0)abre(b0)})();"""
# (110, 22/12/2026) En movil, al pasar de largo los filtros, una copia en una sola fila se queda arriba mientras dure el mapa y la lista.
# Cada boton de la copia pulsa el suyo de arriba, asi que el filtro sigue siendo uno solo.
MAPA_JS += r"""(function(){var F=document.getElementById('me-f');if(!F||!window.IntersectionObserver||!window.matchMedia)return;var B=document.createElement('div'),mq=matchMedia('(max-width: 700px)'),fuera=false,pie=false;B.className='me-ley me-fija';B.setAttribute('role','group');B.setAttribute('aria-label','Tipo de estudio, a mano');B.hidden=true;
function copia(){B.innerHTML='';[].forEach.call(F.querySelectorAll('button'),function(o){var c=o.cloneNode(true);c.addEventListener('click',function(){o.click();copia()});B.appendChild(c)})}
function pinta(){B.hidden=!(fuera&&!pie&&mq.matches)}
F.addEventListener('click',function(){setTimeout(copia,0)});copia();F.parentNode.insertBefore(B,F.nextSibling);
new IntersectionObserver(function(es){var e=es[es.length-1];fuera=!e.isIntersecting&&e.boundingClientRect.top<60;pinta()},{rootMargin:'-60px 0px 0px 0px'}).observe(F);
function elpie(){var p=document.querySelector('body > footer');if(p)new IntersectionObserver(function(es){pie=es[es.length-1].isIntersecting;pinta()}).observe(p)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',elpie);else elpie();if(mq.addEventListener)mq.addEventListener('change',pinta)})();"""
SEC_SIG['mapa-evidencia.html'] = (('evidencia.html', 'Cómo trabajo la evidencia'), ('fuentes.html', 'Fuentes'))
pagina('mapa-evidencia.html', 'Mapa de la evidencia', f'Los {len(MAPA)} estudios que hay detrás de los vídeos y los artículos de Fuerza Basada en Evidencia, en un mapa: qué preguntaron, a cuánta gente y qué salió.',
       'Los estudios que hay detrás, de un vistazo.', f'{len(MAPA)} estudios, por temas. Pulsa uno y te cuento qué preguntaron, qué salió y dónde hay que tener cuidado.', f'''
<section><div class="in">
  <div class="me-ley sube" id="me-f" role="group" aria-label="Tipo de estudio"><button type="button" data-k="" aria-pressed="true">Todos<em>{len(MAPA)}</em></button>{"".join(f'<button type="button" class="t-{k}" data-k="{k}" aria-pressed="false"><i aria-hidden="true">{l}</i>{t}<em>{_MA_C[k]}</em></button>' for k, (l, t) in MAPA_K.items() if _MA_C[k])}</div>
  <p class="me-tam sube"><i class="me-b me-m1" aria-hidden="true"></i><i class="me-b me-m2" aria-hidden="true"></i><i class="me-b me-m3" aria-hidden="true"></i><span>Cuanto más grande, más personas miró el estudio: de cinco a más de dos millones. Con borde de puntos, no lo dice su resumen.</span></p>
  <div class="me-mapa sube" id="me-mapa">{"".join(f'<div class="me-t"><h2>{t}<small>{len(_MA_J[i])} estudios</small></h2><ul>{"".join(_ma_bola(e) for e in _MA_J[i])}</ul></div>' for i, t in MAPA_T)}</div>
</div></section>
<section class="hoja"><div class="in"><div class="entrada sube"><h2>Cómo leerlo</h2></div>
  <ul class="me-como sube">
    <li class="t-meta"><b>Un metaanálisis</b> junta muchos estudios sobre la misma pregunta. Suele ser lo más sólido, si los estudios que junta lo son.</li>
    <li class="t-ensayo"><b>Un ensayo</b> prueba algo y mide qué cambia. Sirve para saber si una cosa causa otra. Si es pequeño, es una pista.</li>
    <li class="t-obs"><b>Un estudio de observación</b> sigue a mucha gente. Enseña qué va junto, no qué causa qué.</li>
    <li class="t-guia"><b>Una guía</b> es lo que decide un grupo de expertos después de leerlo todo.</li>
  </ul>
  <p class="me-nota sube">Grande no quiere decir mejor: un estudio enorme de observación sigue sin demostrar una causa. Las cifras salen del resumen de cada estudio en PubMed o del artículo donde lo cuento.</p>
</div></section>
<section id="lista"><div class="in"><div class="entrada sube"><h2>Uno a uno</h2><p>Los mismos estudios, en lista.</p></div>
  {"".join(f'<div class="me-g"><h3 class="mitos-sub">{t}</h3><div class="me-l">{"".join(_ma_ficha(e) for e in _MA_J[i])}</div></div>' for i, t in MAPA_T)}
  <p class="sec-enl sube"><b>Más</b><a href="fuentes.html">Las fuentes de las herramientas</a><a href="evidencia.html">Cómo trabajo la evidencia</a><a href="mitos.html">Mitos y evidencia</a></p>
</div></section>
<script>{MAPA_JS}</script>''', cta='<div class="cta"><a class="btn claro" href="#me-mapa">Ver el mapa</a><a class="enl" href="#lista">Verlos en lista</a></div>',
       extra='<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Mapa de la evidencia', 'url': WEB + 'mapa-evidencia.html', 'inLanguage': 'es', 'author': PERSONA,
             'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(MAPA), 'itemListElement': [{'@type': 'ListItem', 'position': n, 'item': {'@type': 'ScholarlyArticle', 'name': e['q'], 'about': e['preg'], 'sameAs': e['url']}} for n, e in enumerate(MAPA, 1)]}}, ensure_ascii=False) + '</script>')
_h = open(f'{SAL}/mapa-evidencia.html', encoding='utf-8').read()
_h = _h.replace(f'<meta property="og:image" content="{WEB}og.png">', f'<meta property="og:image" content="{WEB}og/mapa-evidencia.jpg">', 1)
open(f'{SAL}/mapa-evidencia.html', 'w', encoding='utf-8').write(_h)
_ol = json.load(open(_olf, encoding='utf-8')); _ol = [x for x in _ol if x['f'] != 'og/mapa-evidencia.jpg'] + [{'f': 'og/mapa-evidencia.jpg', 't': 'Los estudios que hay detrás, de un vistazo', 's': f'{len(MAPA)} estudios, por temas: qué preguntaron, a cuánta gente y qué salió.', 'e': 'Mapa de la evidencia'}]
open(_olf, 'w', encoding='utf-8').write(json.dumps(_ol, ensure_ascii=False))
_ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8'))
_ix.append({'t': 'Mapa de la evidencia', 'u': 'mapa-evidencia.html', 'd': f'Los {len(MAPA)} estudios de los vídeos y los artículos, por temas.', 'k': 'mapa evidencia estudios ensayos metaanalisis pubmed', 'y': 'Página'})
for _e in MAPA: _ix.append({'t': _e['preg'], 'u': f'mapa-evidencia.html#{_e["id"]}', 'd': f'{_e["res"]} ({_e["q"]})', 'k': MAPA_K[_e['k']][1] + ' estudio', 'y': 'Estudio'})
open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':')))
SEC_PAGS += ['mapa-evidencia.html']
_parchea('fuentes.html', '<p class="sec-enl sube"><b>Sigue por aquí</b>', '<p class="sec-enl sube"><b>Sigue por aquí</b><a href="mapa-evidencia.html">Mapa de la evidencia</a>')
_parchea('evidencia.html', '<p class="sec-enl sube"><b>Compruébalo tú</b>', '<p class="sec-enl sube"><b>Compruébalo tú</b><a href="mapa-evidencia.html">Mapa de la evidencia</a>')
print('mapa de la evidencia:', len(MAPA), 'estudios;', sum(1 for e in MAPA if not e['de']), 'sin artículo')
