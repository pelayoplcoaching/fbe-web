# Preguntas que me hacéis (22/12/2026): preguntas.html y una página por pregunta. Los textos están en preguntas.txt.
# Lo ejecuta interior.py después de cuerpo.py: usa ART, EN_MIN, VIDS, _art_rel, _art_id, FIRMA_FOTO, PERSONA y _olf.
import urllib.parse as _pru
PR_PUB = '2026-12-22'
PR_T = [('creatina', 'Creatina'), ('suplementos', 'Otros suplementos'), ('proteina', 'Proteína'), ('cafe', 'Café y cafeína'), ('fuerza', 'Entrenar fuerza'), ('pruebas', 'Las pruebas de fuerza'),
        ('cardio', 'Moverse más'), ('grasa', 'Grasa de dentro'), ('analiticas', 'Tensión y analíticas'), ('descanso', 'Descanso'), ('evidencia', 'Leer la evidencia')]
def _pr_lee():
    out = []; p = None
    for l in open('preguntas.txt', encoding='utf-8'):
        l = l.rstrip()
        if l.startswith('@@'):
            s, _, t = l[2:].partition('|'); p = {'s': s.strip(), 't': t.strip(), 'r': [], 'f': [], 'l': '', 'v': None, 'm': []}; out.append(p); continue
        if not l or l.startswith('#') or p is None: continue
        k, x = l[0], l[2:].strip()
        if k == 'r': p['r'].append(x)
        elif k == 'f': d, _, c = x.partition(' | '); p['f'].append((d.strip(), c.strip()))
        elif k == 'v':
            i, mm, tx = (x.split(' ', 2) + [''])[:3]; a, b = mm.split(':'); s = int(a) * 60 + int(b)
            if not tx: tx = next((y for z, _, y in EN_MIN[i] if z == s), ''); assert tx, f'preguntas: {p["s"]}: {i} {mm} no está en en-un-minuto.txt'
            p['v'] = (i, s, mm, tx)
        elif k == 'm': p['m'] = [y.strip() for y in x.split(',')]
        else: p[k] = x
    assert len({p['s'] for p in out}) == len(out) and all(p['t'] in dict(PR_T) and p.get('p') and p.get('c') and p['r'] for p in out), 'preguntas: falta algo'
    return out
PREG = _pr_lee()
SEC_SIG['preguntas.html'] = (('aprende.html', 'Aprende'), ('mitos.html', 'Mitos y evidencia'))
_PR_A = {a['slug']: a['arch'] for a in ART}
for _p in PREG:
    _p['arch'] = f'pregunta-{_p["s"]}.html'
    # los artículos se escriben siempre boletin-<slug>.html; si es de vídeo, aquí se pone su dirección de verdad
    _p['m'] = [_PR_A.get(re.sub(r'^boletin-|\.html$', '', u), u) if u.startswith('boletin-') else u for u in _p['m']]
_PRV = {v['id']: v for v in VIDS}
def _pre(t): return _html.escape(t, quote=False)
def _pr_doi(d): return d if d.startswith('http') else 'https://doi.org/' + _pru.quote(d, safe='/().-:;')
def _pr_resto(p):
    # otras del mismo tema (las que van detrás, en círculo) y, si faltan, de los demás
    l = [x for x in PREG if x['t'] == p['t']]; k = l.index(p); l = l[k + 1:] + l[:k]
    if len(l) < 4: n = PREG.index(p); l += [x for x in PREG[n + 1:] + PREG[:n] if x['t'] != p['t']][:4 - len(l)]
    return l[:4]
_pr_og = []
for _p in PREG:
    v = _p['v']; vv = _PRV[v[0]] if v else None
    vh = (f'<a class="pr-v" href="videos.html#v-{v[0]}&amp;t={v[1]}"><time>{v[2]}</time><span>{_pre(v[3])}<small>{_pre(vv["t"])}</small></span></a>') if v else ''
    fh = ('<h2>Los estudios</h2><ul class="pr-f">' + ''.join(f'<li><a href="{_pr_doi(d)}" rel="noopener">{_pre(c)}</a></li>' for d, c in _p['f']) + '</ul>') if _p['f'] else ''
    mh = ''.join(f'<li><a href="{u}">{_pre(_art_rel(u)[0])}</a></li>' for u in _p['m'])
    oh = ''.join(f'<li><a href="{x["arch"]}">{_pre(x["p"])}</a></li>' for x in _pr_resto(_p))
    desc = _p['c'] if len(_p['c']) <= 158 else _p['c'][:156].rsplit(' ', 1)[0] + '…'
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'url': WEB + _p['arch'], 'name': _p['p'], 'inLanguage': 'es', 'datePublished': PR_PUB, 'dateModified': PR_PUB, 'author': PERSONA,
          'isPartOf': {'@type': 'WebSite', 'name': 'Fuerza Basada en Evidencia', 'url': WEB},
          'mainEntity': [{'@type': 'Question', 'name': _p['p'], 'acceptedAnswer': {'@type': 'Answer', 'text': ' '.join([_p['c']] + _p['r'] + ([_p['l']] if _p['l'] else [])), 'url': WEB + _p['arch'],
                          **({'citation': [{'@type': 'ScholarlyArticle', 'name': c, 'sameAs': _pr_doi(d)} for d, c in _p['f']]} if _p['f'] else {})}}]}
    pagina(_p['arch'], _p['p'], desc, _pre(_p['p']), f'{dict(PR_T)[_p["t"]]} · Pregunta de los comentarios', f'''
<section class="art-s"><div class="in art-in"><article class="art prosa pr">
<p class="pr-c"><b>Respuesta corta</b>{_pre(_p["c"])}</p>
{"".join(f"<p>{_pre(x)}</p>" for x in _p["r"])}
{f'<p class="pr-l"><b>Ojo</b>{_pre(_p["l"])}</p>' if _p["l"] else ""}
{f"<h2>Lo digo en el vídeo</h2>{vh}" if vh else ""}
{fh}
<p class="art-orig">Es información general, no una consulta: no conozco tu caso. Si tienes una enfermedad o tomas medicación, háblalo con tu médico.</p>
</article><div class="art-lado"><div class="art-rel sube"><p class="art-rel-t">Para seguir</p><ul>{mh}</ul></div>
<div class="art-rel sube"><p class="art-rel-t">Otras preguntas</p><ul>{oh}</ul></div><p class="art-mas"><a class="enl" href="preguntas.html">Todas las preguntas</a></p></div></div></section>''',
           padre=('preguntas.html', 'Preguntas'), extra='<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>')
    f_ = f'{SAL}/{_p["arch"]}'; h = open(f_, encoding='utf-8').read()
    if os.path.exists(f'web-img/web-preg-{_p["t"]}.webp'): h = re.sub(r'<div class="marca-agua">.*?</div>', lambda m: ilus(f'web-preg-{_p["t"]}'), h, count=1, flags=re.S)  # cabecera del tema, si existe
    fi = (f'<p class="firma">{FIRMA_FOTO}<span class="firma-t"><span class="firma-q">Por <a href="quien-soy.html">Pelayo Fernández Cidón</a>, médico internista</span>'
          f'<span class="firma-m"><span class="firma-f">Publicado el <time datetime="{PR_PUB}" title="{fecha_es(PR_PUB)}">{_dmy(PR_PUB)}</time></span><a class="firma-e" href="evidencia.html">Cómo trabajo la evidencia</a></span></span></p>')
    h = re.sub(r'(<header class="hero mini[^>]*>.*?<p class="sub">.*?</p>)', lambda m: m.group(1) + fi, h, count=1, flags=re.S)
    h = h.replace(f'<meta property="og:image" content="{WEB}og.png">', f'<meta property="og:image" content="{WEB}og/{_p["arch"][:-5]}.jpg">', 1); _pr_og.append({'f': f'og/{_p["arch"][:-5]}.jpg', 't': _p['p'], 's': _p['c'] if len(_p['c']) <= 150 else _p['c'][:147].rsplit(' ', 1)[0] + '…', 'e': dict(PR_T)[_p['t']], 'i': f'web-preg-{_p["t"]}'})
    h = h.replace('</head>', '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'WebPage', 'url': WEB + _p['arch'], 'inLanguage': 'es', 'datePublished': PR_PUB, 'dateModified': PR_PUB, 'author': PERSONA}, ensure_ascii=False) + '</script></head>', 1)
    open(f_, 'w', encoding='utf-8').write(h)
PR_JS = r"""(function(){var q=document.getElementById('pr-q');if(!q)return;var L=[].slice.call(document.querySelectorAll('.pr-g li')),G=[].slice.call(document.querySelectorAll('.pr-g')),n=document.getElementById('pr-n');
function no(t){return String(t).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')}L.forEach(function(l){l._t=no(l.textContent+' '+(l.dataset.k||''))});
function pinta(){var w=no(q.value).split(/[^a-z0-9]+/).filter(function(x){return x.length>1&&!/^(que|para|con|los|las|una|por|del|como|puedo|es|si|la|el|de|en|mi|me|tomar)$/.test(x)}),k=0;
L.forEach(function(l){var ok=w.every(function(x){return l._t.indexOf(x.length>4?x.replace(/(es|s)$/,''):x)>=0});l.hidden=!ok;if(ok)k++});G.forEach(function(g){g.hidden=!g.querySelector('li:not([hidden])')});
n.textContent=k===L.length?'':(k===1?'1 pregunta':k+' preguntas');document.getElementById('pr-no').hidden=!!k}
document.querySelector('[data-busca]').addEventListener('click',function(){var b=document.querySelector('.cab .busca-b');if(b)b.click()});q.addEventListener('input',pinta);q.closest('form').addEventListener('submit',function(e){e.preventDefault()})})();"""
_PR_G = [(i, t, [p for p in PREG if p['t'] == i]) for i, t in PR_T]
def _pr_mini(i):  # miniatura del tema junto a su título: el cuadrado derecho de la cabecera
    f = f'web-img/web-preg-{i}.webp'
    if not os.path.exists(f): return ''
    from PIL import Image as _PI
    _PI.open(f).convert('RGB').crop((104, 0, 864, 760)).resize((176, 176), _PI.LANCZOS).save(f'{SAL}/img/preg-{i}.webp', quality=80, method=6); return f'<img src="img/preg-{i}.webp" alt="" width="176" height="176" loading="lazy" decoding="async">'
pagina('preguntas.html', 'Preguntas que me hacéis', f'{len(PREG)} preguntas de los comentarios del canal, con respuesta corta, el porqué, el estudio y el minuto del vídeo.',
       'Preguntas que me hacéis.', f'{len(PREG)} preguntas sacadas de los comentarios de YouTube. Primero la respuesta corta; debajo, el porqué y los estudios.', f'''
<section><div class="in"><form class="pr-b sube" role="search"><label for="pr-q">Busca tu pregunta</label><input id="pr-q" type="search" placeholder="café, rodilla, analítica…" autocomplete="off"><p id="pr-n" role="status"></p></form>
<nav class="pr-i" aria-label="Temas">{"".join(f'<a href="#t-{i}">{t}</a>' for i, t, l in _PR_G if l)}</nav>
<p id="pr-no" class="pr-no" hidden>Con esas palabras no hay ninguna. Prueba con el <button type="button" class="enl" data-busca>buscador de la web</button> o déjamela en los comentarios del último vídeo.</p>
<div class="pr-gs">{"".join(f'<div class="pr-g" id="t-{i}"><h2>{_pr_mini(i)}{t}</h2><ul>{"".join(f"<li><a href={chr(34)}{p['arch']}{chr(34)}><b>{_pre(p['p'])}</b><span>{_pre(p['c'])}</span></a></li>" for p in l)}</ul></div>' for i, t, l in _PR_G if l)}</div>
<p class="sec-enl sube"><b>¿Tienes otra?</b><a href="https://www.youtube.com/@FuerzaBasadaEnEvidencia/videos" rel="noopener">Déjamela en el último vídeo</a><a href="dudas.html">Dudas sobre la asesoría</a><a href="mitos.html">Mitos y evidencia</a></p>
</div></section><script>{PR_JS}</script>''', extra='<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Preguntas que me hacéis', 'url': WEB + 'preguntas.html', 'inLanguage': 'es', 'author': PERSONA,
       'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(PREG), 'itemListElement': [{'@type': 'ListItem', 'position': n, 'name': p['p'], 'url': WEB + p['arch']} for n, p in enumerate(PREG, 1)]}}, ensure_ascii=False) + '</script>')
_h = open(f'{SAL}/preguntas.html', encoding='utf-8').read(); _h = _h.replace(f'<meta property="og:image" content="{WEB}og.png">', f'<meta property="og:image" content="{WEB}og/preguntas.jpg">', 1); open(f'{SAL}/preguntas.html', 'w', encoding='utf-8').write(_h)
_ol = json.load(open(_olf, encoding='utf-8')); _ol = [x for x in _ol if not x['f'].startswith(('og/preguntas.', 'og/pregunta-'))] + _pr_og + [{'f': 'og/preguntas.jpg', 't': 'Preguntas que me hacéis', 's': 'Respuesta corta, el porqué, el estudio y el minuto del vídeo.', 'e': 'Preguntas'}]; open(_olf, 'w', encoding='utf-8').write(json.dumps(_ol, ensure_ascii=False))
_ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8'))
_ix.append({'t': 'Preguntas que me hacéis', 'u': 'preguntas.html', 'd': f'{len(PREG)} preguntas de los comentarios, con su respuesta.', 'k': 'preguntas dudas comentarios respuestas', 'y': 'Página'})
for _p in PREG: _ix.append({'t': _p['p'], 'u': _p['arch'], 'd': _p['c'], 'k': dict(PR_T)[_p['t']], 'y': 'Pregunta'})
open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':')))
SEC_PAGS += ['preguntas.html'] + [p['arch'] for p in PREG]
print('preguntas:', len(PREG), '; sin vídeo', sum(1 for p in PREG if not p['v']), '; sin estudio', sum(1 for p in PREG if not p['f']))
