# Boletines como artículos de la web (24/11/2026). Lo ejecuta interior.py después de app.py y antes del sitemap.
# Cada archivo de articulos/*.md es un boletín ya enviado, con el texto de Pelayo tal cual salió en su versión web de
# MailerLite (leída desde su Chrome). Se quita solo lo que es de correo: el «Hola», la firma, el pie, la petición de
# responder al correo, los huecos de plantilla que se colaron en algún envío y el enlace directo al PDF de la guía
# (es para los suscriptores). Formato: cabecera entre --- (slug, fecha, u = versión web de MailerLite, titulo, corto,
# desc, video, rel, img) y el cuerpo en un markdown sencillo: párrafos, «## » títulos, «> » cita, «1. » lista numerada, «- » puntos, «### » subtítulo,
# **negrita** y [texto](enlace).
# Sale boletin-<slug>.html (subpágina del archivo del boletín) con firma, fecha, vídeo, «Pruébalo tú», invitación al
# boletín y datos para buscadores (BlogPosting). En toda la web, los enlaces a la versión de MailerLite de ese envío pasan
# a apuntar al artículo; entra en el sitemap, en el buscador (tipo «Artículo») y en Novedades no (ya está el envío).
# (21/12/2026) Artículos de vídeo: los que llevan «tipo: video» en la cabecera (articulos/v-*.md) no vienen de un boletín, sino de
# un vídeo que no tenía versión escrita. Salen como video-<slug>.html, cuelgan de Vídeos y no llevan `u`. Entre todos, los 44 vídeos
# tienen su página. En el cuerpo, {m:ss} es un enlace a ese minuto del vídeo. Todos los artículos con vídeo llevan arriba
# «En un minuto» (en-un-minuto.txt, lo lee videos.py) y abajo, plegado, lo que dice el vídeo por capítulos (dicho/).
import glob as _ag, html as _ah
_ART_PUB = '2026-12-21'  # fecha en que se publicaron los artículos de vídeo; `pub:` en la cabecera la cambia
def _firma_act(a):  # «act: fecha | qué ha cambiado»: la firma dice también cuándo se actualizó
    d = a.get('act', '').partition('|')[0].strip()
    return f', actualizado el <time datetime="{d}" title="{fecha_es(d)}">{_dmy(d)}</time>' if d else ''
def _art_lee(p):
    t = open(p, encoding='utf-8').read()
    _, cab, cuerpo = t.split('---', 2)
    m = {}
    for l in cab.strip().splitlines():
        k, v = l.split(':', 1); m[k.strip()] = v.strip()
    m['es_vid'] = m.get('tipo') == 'video'
    m['cuerpo'] = cuerpo.strip(); m['arch'] = f"{'video' if m['es_vid'] else 'boletin'}-{m['slug']}.html"
    m['rel'] = [x.strip() for x in m.get('rel', '').split(',') if x.strip()]
    return m
ART = sorted((_art_lee(p) for p in _ag.glob('articulos/*.md')), key=lambda a: a['fecha'], reverse=True)

_ART_V = ['']  # vídeo del artículo que se está escribiendo
_ART_MIN = re.compile(r'\s*\{(\d+):(\d\d)\}')
def _art_min_a(m):
    s = int(m.group(1)) * 60 + int(m.group(2))
    return f' <a class="art-min" href="videos.html#v-{_ART_V[0]}&amp;t={s}"><span class="oculto">Ver el vídeo en </span>{m.group(1)}:{m.group(2)}</a>' if _ART_V[0] else ''
def _art_inl(s):
    s = _ah.escape(s, quote=False)
    s = _ART_MIN.sub(_art_min_a, s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    def _a(m):
        t, u = m.group(1), m.group(2)
        ext = u.startswith('http')
        return f'<a href="{u}"' + (' rel="noopener"' if ext else '') + f'>{t}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', _a, s)

import unicodedata as _aud
def _art_id(t):
    t = _aud.normalize('NFD', re.sub(r'<[^>]+>|\*\*|\{[\d:]+\}', '', t).strip()).encode('ascii', 'ignore').decode().lower()
    return 's-' + (re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:40] or 'x')
_ART_FUENTE = re.compile(r'doi\.org|doi:|pubmed|\(\d{4}\)|^\[[^\]]+\]\(https?://', re.I)
# La receta (22/12/2026; puntos 71, 72 y 80 de las 150 mejoras de diseño): en «Qué hacer con esto», las cifras van en una tarjeta
# con forma de receta. No cambia ninguna cifra; añade el título, la firma y el aviso. Estilos .receta en equi.css.
_RX = '<svg class="rx" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 21V3h6a4.5 4.5 0 0 1 0 9H6m5 0 8 9m0-7-6 7"/></svg>'
_RECETA_A = f'<div class="receta"><p class="receta-t">{_RX}<span>La receta</span></p>'
_RECETA_Z = ('<p class="receta-f"><span class="receta-q">' + globals().get('RUBRICA', '') + '<b>Pelayo Fernández Cidón</b>, médico internista<small>Col. n.º ' + str(globals().get('COLEGIADO', ''))
             + '</small></span><small class="receta-a">Pauta general de ejercicio. No sustituye a tu médico.</small></p></div>')
_RECETA_SEC = re.compile(r'qu[eé] hac(?:er|es) con esto', re.I)
# Solo si TODAS las cifras son de ejercicio (series, repeticiones, dias, minutos...): el aviso aprobado dice «de ejercicio»,
# asi que una lista con gramos de proteina, comidas o suplementos se queda como estaba.
_RECETA_UD = re.compile(r'^[\d\s.,/\-–]+(?:series?|repeticiones|reps?|d[ií]as?|minutos?|min|segundos?|sesi[oó]n(?:es)?|veces|pasos|horas?|semanas?)\b', re.I)
def _receta_vale(sec, cf):
    return bool(_RECETA_SEC.search(sec)) and all(_RECETA_UD.match(re.sub(r'[*_]', '', c).strip()) for c, _ in cf)
def _art_cifras(items):
    # (mejora 12) puntos que empiezan por una cifra en negrita: fichas con el número grande
    if not 2 <= len(items) <= 4: return None
    out = []
    for x in items:
        m = re.match(r'\*\*([^*]{1,22})\*\*\s*(.*)$', x)
        if not m or not re.search(r'\d', m.group(1)): return None
        out.append((m.group(1).rstrip(':').strip(), m.group(2)))
    return out
def _art_html(md, indice=None):
    out, lista = [], []
    sec = ''
    bloques = [b.strip() for b in re.split(r'\n\s*\n', md) if b.strip()]
    # (mejora 15) «La evidencia»: desde su título hasta el último bloque con una cita o un DOI, en un recuadro
    ev_ini = ev_fin = -1
    for i, b in enumerate(bloques):
        if b.startswith('## ') and re.sub(r'[*¿?]', '', b[3:]).strip().lower().startswith('la evidencia'):
            j = i + 1; ult = -1
            while j < len(bloques) and not bloques[j].startswith('## '):
                if _ART_FUENTE.search(bloques[j]): ult = j
                j += 1
            if ult > i: ev_ini, ev_fin = i, ult
            break
    def cierra():
        if lista: out.append('<ol class="art-lista">' + ''.join(f'<li>{_art_inl(x)}</li>' for x in lista) + '</ol>'); lista.clear()
    for n, b in enumerate(bloques):
        if re.match(r'\d+\.\s', b):
            for l in b.splitlines():
                l = l.strip()
                if re.match(r'\d+\.\s', l): lista.append(re.sub(r'^\d+\.\s+', '', l))
                elif lista: lista[-1] += ' ' + l
            continue
        cierra()
        if all(l.strip().startswith('- ') for l in b.splitlines()):
            items = [l.strip()[2:] for l in b.splitlines()]
            cf = _art_cifras(items)
            if cf:
                ul = '<ul class="art-cifras">' + ''.join(f'<li><b>{_art_inl(c)}</b><span>{_art_inl(r)}</span></li>' for c, r in cf) + '</ul>'
                out.append(_RECETA_A + ul + _RECETA_Z if _receta_vale(sec, cf) else ul)
            else: out.append('<ul class="art-puntos">' + ''.join(f'<li>{_art_inl(x)}</li>' for x in items) + '</ul>')
        elif re.fullmatch(r'\{\{graf [a-z]+\}\}', b): out.append(GRAF[b[7:-2]])
        elif re.fullmatch(r'\{\{anim [a-z]+\}\}', b): out.append(ANIM[b[7:-2]])
        elif b.startswith('### '): out.append(f'<h3>{_art_inl(b[4:])}</h3>')
        elif b.startswith('## '):
            # (mejoras 9-11) id para el índice y ancla «#» al pasar el ratón
            t = _art_inl(b[3:]); i_ = _art_id(b[3:])
            sec = b[3:]
            if indice is not None: indice.append((i_, re.sub(r'<[^>]+>', '', _art_inl(_ART_MIN.sub('', b[3:])))))
            out.append(f'<h2 id="{i_}">{t}<a class="art-ancla" href="#{i_}" aria-label="Enlace a esta sección">#</a></h2>')
        elif b.startswith('> '): out.append(f'<blockquote class="art-cita"><p>{_art_inl(b[2:])}</p></blockquote>')
        else:
            txt = " ".join(x.strip() for x in b.splitlines())
            plano = re.sub(r'\*\*', '', txt)
            cl = ' class="art-tarea"' if plano.startswith('Esta semana te propongo') else ' class="art-pd"' if plano.startswith('P. D.') else ''
            out.append(f'<p{cl}>{_art_inl(txt)}</p>')
        if n == ev_ini: out[-1] = '<div class="art-evid">' + out[-1]
        if n == ev_fin: out[-1] += '</div>'
    cierra()
    return '\n'.join(out)

def _art_min(md): return max(2, round(len(re.findall(r'\w+', _ART_MIN.sub('', md))) / 200))
_ART_DE = {}  # vídeo -> (archivo, título corto) del artículo que lo cuenta
def _art_enmin(i):
    # «En un minuto»: las ideas del vídeo con su minuto (EN_MIN, de videos.py)
    l = EN_MIN.get(i)
    if not l: return ''
    return ('<section class="art-un" aria-labelledby="en-un-minuto"><h2 id="en-un-minuto">En un minuto</h2><ul>'
            + ''.join(f'<li><a class="art-min" href="videos.html#v-{i}&amp;t={s}"><span class="oculto">Ver el vídeo en </span>{m}</a><span>{_ah.escape(x, quote=False)}</span></li>' for s, m, x in l) + '</ul></section>')
def _art_texto(v):
    # lo que dice el vídeo, por capítulos y en párrafos cortos, cada uno con su minuto
    fr = DICHO.get(v['id'])
    if not fr: return ''
    caps = vid_caps(v); cortes = [c[0] for c in caps] or [0]; out = []; k = -1; par = []; ini = 0
    def suelta():
        if par: out.append(f'<p><a class="art-min" href="videos.html#v-{v["id"]}&amp;t={ini}"><span class="oculto">Ver el vídeo en </span>{ini // 60}:{ini % 60:02d}</a> {_ah.escape(re.sub(r'"([^"]+)"', r'«\1»', " ".join(par)), quote=False)}</p>'); par.clear()
    for n, (s, f) in enumerate(fr):
        sig_s = fr[n + 1][0] if n + 1 < len(fr) else vid_seg(v['d'])
        # una frase pertenece al capítulo en el que empieza su mayor parte
        while k + 1 < len(cortes) and (s + sig_s) / 2 >= cortes[k + 1]:
            suelta(); k += 1
            if caps: out.append(f'<h3>{_ah.escape(caps[k][2], quote=False)}</h3>')
        if not par: ini = s
        par.append(f)
        if len(' '.join(par)) > 330: suelta()
    suelta()
    return ('<details class="art-dicho"><summary>Lo que digo en el vídeo, palabra por palabra</summary><p class="art-dicho-n">Es el texto de los subtítulos, corregido y por capítulos. '
            'Puede quedar alguna errata. Pulsa un minuto y el vídeo empieza ahí.</p>' + ''.join(out) + '</details>')
_ART_VID = {v['id']: v for v in json.load(open('videos.json', encoding='utf-8'))}
# (mejora 11) índice del lateral: marca la sección en la que estás (aria-current, que el recorte de CSS conserva)
ART_IND_JS = r"""<script>(function(){var L=[].slice.call(document.querySelectorAll('.art-indice a'));if(!L.length)return;var H=L.map(function(a){return document.getElementById(a.getAttribute('href').slice(1))}),pend=0;
function marca(){pend=0;var k=-1;for(var i=0;i<H.length;i++){if(H[i]&&H[i].getBoundingClientRect().top<innerHeight*.35)k=i}L.forEach(function(a,i){if(i===k)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')})}
addEventListener('scroll',function(){if(!pend){pend=1;requestAnimationFrame(marca)}},{passive:true});marca()})();</script>"""
_ART_T = {u: (t, ic) for u, _s, ic, t, *_ in HERR_MAS}
def _art_rel(u):
    if u.startswith('http'): return ('Calcular mi número de proteína', 'balanza') if 'calculadoradeproteina' in u else (u, 'enlace')
    b = u.split('#')[0]
    if b in _ART_T: return _ART_T[b][0], _ART_T[b][1]
    for a in ART:
        if a['arch'] == b: return a.get('corto') or a['titulo'], 'libro'
    nombres = {'mitos.html': 'Mitos y evidencia', 'glosario.html': 'Glosario', 'recetas.html': 'Recetas con proteína', 'chequeo.html': 'Chequeo de 10 minutos',
               'empieza-aqui.html': 'Empieza aquí', 'pauta-activa.html': 'Pauta Activa', 'profesionales.html': 'Para profesionales sanitarios', 'mis-resultados.html': 'Mis resultados', 'puesta-a-punto.html': 'Puesta a punto',
               'evidencia.html': 'Cómo trabajo la evidencia', 'mapa-evidencia.html': 'Mapa de la evidencia', 'cuerpo.html': 'Tu cuerpo, por partes', 'preguntas.html': 'Preguntas que me hacéis', 'fuentes.html': 'Fuentes', 'programas.html': 'Programas', 'videos.html': 'Vídeos', 'medios.html': 'En los medios', 'boletin.html': 'Archivo del boletín'}
    for t in TEMAS:
        if b == f"tema-{t['id']}.html": return f"Todo sobre {t['corto'].lower()}", 'libro'
    if b == 'mitos.html' and '#' in u:
        mid = u.split('#')[1]
        for m in MITOS:
            if m[0] == mid: return f'Mito: {m[2]}', 'libro'
    if b not in nombres: print(f'AVISO articulos: falta el nombre de {b} en _art_rel', file=__import__('sys').stderr)
    return nombres.get(b, b), 'libro'

_ART_OG = []
for _k, a in enumerate(ART):
    arch = a['arch']; f = a['fecha']; ev = a['es_vid']; _ART_V[0] = a.get('video', '')
    # `act: fecha | qué ha cambiado` en la cabecera: nota de actualización al pie y dateModified
    act_f, _, act_t = [x.strip() for x in a.get('act', '').partition('|')]
    act_h = f'<p class="art-orig art-act"><b>Actualizado el {fecha_es(act_f)}:</b> {_ah.escape(act_t)}</p>' if act_f else ''
    if a.get('video'): _ART_DE[a['video']] = (arch, a.get('corto') or a['titulo'])
    sig = ART[_k + 1] if _k + 1 < len(ART) else ART[0]  # (análisis 8/12/2026) el siguiente (más antiguo; tras el último, el más reciente)
    corto = a.get('corto') or a['titulo']
    vid = _ART_VID.get(a.get('video', ''))
    v_html = ''
    if vid:
        v_html = (f'<a class="art-vid sube" href="videos.html#v-{vid["id"]}"><span class="art-vid-i"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg></span>'
                  f'<span><small>Te lo explico en vídeo</small><b>{_ah.escape(vid["t"])}</b><span class="art-vid-d"><span class="oculto">Duración: </span>{vid["d"]}</span></span></a>')
    rel = ''.join(f'<li><a href="{u}"' + (' rel="noopener"' if u.startswith('http') else '') + f'>{_ah.escape(_art_rel(u)[0])}</a></li>' for u in a['rel'])
    # (mejora 66) si el artículo enlaza una página de tema, la invitación al boletín usa ese tema; si no, el de su primera herramienta
    tema = next((t for u in a['rel'] for t in TEMAS if u.split('#')[0] == f"tema-{t['id']}.html"), None)
    for u in ([] if tema else a['rel']):
        tema = _bc_tema(u.split('#')[0])
        if tema: break
    ind = []; art_h = _art_html(a['cuerpo'], ind)
    # (66) la rubrica cierra el texto, como en una carta; si el articulo ya lleva receta (que va firmada), no se repite
    if 'class="receta"' not in art_h: art_h += '\n<p class="art-firma">' + RUBRICA + '</p>'
    ind_h = (f'<nav class="art-indice sube" aria-label="En este artículo"><p class="art-rel-t">En este artículo</p><ol>'
             + ''.join(f'<li><a href="#{i_}">{_ah.escape(t, quote=False)}</a></li>' for i_, t in ind) + '</ol></nav>') if len(ind) >= 2 else ''
    cuerpo = f'''<section class="art-s"><div class="in art-in">
<article class="art prosa">
{_art_enmin(vid['id']) if vid else ''}
{art_h}
{_art_texto(vid) if vid else ''}
<p class="art-orig">{f'Este texto sale del vídeo del {fecha_es(f)}, ordenado para leerlo. <a href="videos.html#v-{a["video"]}">Ver el vídeo</a>.' if ev else f'Este texto salió en el boletín del {fecha_es(f)}. <a href="{a["u"]}" rel="noopener">Ver el correo original</a>.'}</p>
{act_h}
{f'<a class="art-sig sube" href="{sig["arch"]}"><small>Siguiente artículo</small><b>{_ah.escape(sig["titulo"])}</b><span>Del {"vídeo" if sig["es_vid"] else "boletín"} del {fecha_es(sig["fecha"])}</span></a>' if sig is not a else ''}
</article>
<div class="art-lado">{v_html}{ind_h}{f'<div class="art-rel sube"><p class="art-rel-t">Pruébalo tú</p><ul>{rel}</ul></div>' if rel else ''}
<p class="art-mas"><a class="enl" href="{'videos.html#todos' if ev else 'boletin.html'}">{'Todos los vídeos' if ev else 'Todos los envíos del boletín'}</a></p></div>
</div></section>{ART_IND_JS if ind_h else ''}
{_bc_bloque(tema)}'''
    if 'class="gf"' in cuerpo: cuerpo += GRAF_JS
    if 'class="anim"' in cuerpo: cuerpo += ANIM_JS
    pagina(arch, corto, a['desc'], _ah.escape(a['titulo']), f'Del {"vídeo" if ev else "boletín"} del {fecha_es(f)} · lectura de {_art_min(a["cuerpo"])} minutos', cuerpo,
           padre=('videos.html', 'Vídeos') if ev else ('newsletter.html', 'Boletín'))
    p = f'{SAL}/{arch}'; h = open(p, encoding='utf-8').read()
    # miga Inicio / Boletín / Archivo / artículo, y «Anterior» al archivo
    if not ev: h = h.replace('<a href="newsletter.html">Boletín</a> / ', '<a href="newsletter.html">Boletín</a> / <a href="boletin.html">Archivo</a> / ', 1)
    if not ev: h = re.sub(r'(<nav class="sigue"[^>]*><div class="in"><a href=")newsletter\.html("><small>Anterior</small><b>)[^<]*', r'\1boletin.html\2Archivo del boletín', h, count=1)
    if sig is not a: h = re.sub(r'(<nav class="sigue".*?<a class="der" href=")[^"]*("><small>Siguiente</small><b>)[^<]*', lambda m: m.group(1) + sig['arch'] + m.group(2) + _ah.escape(sig.get('corto') or sig['titulo']), h, count=1, flags=re.S)
    if a.get('img') and os.path.exists(f"web-img/{a['img']}.webp"):
        h = re.sub(r'<div class="marca-agua">.*?</svg></div>', ilus(a['img']), h, count=1, flags=re.S)
    fp = a.get('pub') or (_ART_PUB if ev else f)
    fi = (f'<p class="firma">{FIRMA_FOTO}<span class="firma-t"><span class="firma-q">Por <a href="quien-soy.html">Pelayo Fernández Cidón</a>, médico internista</span>'
          f'<span class="firma-m"><span class="firma-f">Publicado el <time datetime="{fp}" title="{fecha_es(fp)}">{_dmy(fp)}</time>{_firma_act(a)}</span><a class="firma-e" href="evidencia.html">Cómo trabajo la evidencia</a></span></span></p>')
    h = re.sub(r'(<header class="hero mini[^>]*>.*?<p class="sub">.*?</p>)', lambda m: m.group(1) + fi, h, count=1, flags=re.S)
    ld = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': corto[:110], 'description': a['desc'], 'url': WEB + arch, 'mainEntityOfPage': WEB + arch,
          'datePublished': fp, 'dateModified': act_f or fp, 'inLanguage': 'es', 'author': PERSONA, 'image': f"{WEB}og/{arch[:-5]}.jpg",
          'publisher': {'@type': 'Organization', 'name': 'Fuerza Basada en Evidencia', 'url': WEB, 'logo': {'@type': 'ImageObject', 'url': WEB + 'icono-512.png'}},
          'isPartOf': {'@type': 'WebSite', 'name': 'Fuerza Basada en Evidencia', 'url': WEB} if ev else {'@type': 'Blog', 'name': 'Boletín de Fuerza Basada en Evidencia', 'url': WEB + 'boletin.html'}}
    if vid:
        ld['video'] = {'@type': 'VideoObject', 'name': vid['t'], 'description': vid_desc(vid), 'uploadDate': vid_hora(vid), 'duration': vid_iso(vid['d']), 'inLanguage': 'es',
                       'thumbnailUrl': vid_mini(vid['id'], 'hq'), 'embedUrl': f'https://www.youtube-nocookie.com/embed/{vid["id"]}', 'contentUrl': f'https://www.youtube.com/watch?v={vid["id"]}'}
    h = h.replace('</head>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script></head>', 1)
    # (análisis 8/12/2026) imagen propia al compartir: og/boletin-<slug>.jpg con su título y su ilustración (la dibuja og.mjs)
    h = h.replace(f'<meta property="og:image" content="{WEB}og.png">', f'<meta property="og:image" content="{WEB}og/{arch[:-5]}.jpg">', 1)
    _ART_OG.append({'f': f'og/{arch[:-5]}.jpg', 't': a['titulo'], 's': (a['desc'] if len(a['desc']) <= 150 else a['desc'][:147].rsplit(' ', 1)[0] + '…'),
                    'e': f'{"Vídeo" if ev else "Boletín"} · {fecha_es(f)}', **({'i': a['img']} if a.get('img') and os.path.exists(f"web-img/{a['img']}.webp") else {})})
    open(p, 'w', encoding='utf-8').write(h)

_olf = f'{SAL}/og/lista.json'
_ol = [x for x in (json.load(open(_olf, encoding='utf-8')) if os.path.exists(_olf) else []) if not x['f'].startswith(('og/boletin-', 'og/video-'))]
open(_olf, 'w', encoding='utf-8').write(json.dumps(_ol + _ART_OG, ensure_ascii=False))
# En toda la web, el enlace a la versión de MailerLite de un envío con artículo pasa a ser el artículo
_ART_U = {a['u']: a['arch'] for a in ART if a.get('u')}
for _f in _ag.glob(f'{SAL}/*.html'):
    _es_art = os.path.basename(_f) in {a['arch'] for a in ART}
    _t = open(_f, encoding='utf-8').read(); _n = _t
    for u, ar in _ART_U.items():
        if u not in _n: continue
        if _es_art:
            # (mejora 67) dentro de un artículo, «Lo último que he escrito» va a los artículos; «Ver el correo original» se queda en MailerLite
            _n = re.sub(r'(<a class="bol-cta-a" )href="' + re.escape(u) + r'"(\s+target="_blank")?(\s+rel="noopener")?', r'\1' + f'href="{ar}"', _n)
        else: _n = re.sub(r'href="' + re.escape(u) + r'"(\s+target="_blank")?(\s+rel="noopener")?', f'href="{ar}"', _n)
    # (mejora 28) el artículo se abre en la misma pestaña: fuera el aviso «se abre en una pestaña nueva»
    _n = re.sub(r'(<a [^>]*href="boletin-[a-z0-9-]+\.html"[^>]*>(?:(?!</a>).)*?)<span class="oculto"> \(se abre en una pestaña nueva\)</span>', r'\1', _n, flags=re.S)
    # (mejora 26) en el archivo, los envíos que se leen en la web llevan la etiqueta «Artículo»
    if os.path.basename(_f) == 'boletin.html':
        _n = re.sub(r'(<a class="bol-it" href="boletin-[a-z0-9-]+\.html"[^>]*>(?:(?!</a>).)*?<span class="bol-tags">)', r'\1<span class="bt-art">Artículo</span>', _n, flags=re.S)
        # (análisis 8/12/2026) filtro «En la web»: los artículos llevan también el tema «art»
        _n = re.sub(r'(<a class="bol-it" href="boletin-[a-z0-9-]+\.html" data-t=")([^"]*)"', r'\1\2 art"', _n)
        _n = re.sub(r'(<div class="fases claras" id="bol-f"[^>]*>.*?)</div>', lambda m: m.group(1) + f'<button type="button" data-t="art" aria-pressed="false">En la web<em>{len(_ART_U)}</em></button></div>', _n, count=1, flags=re.S)
    if _n != _t: open(_f, 'w', encoding='utf-8').write(_n)
# buscador y sitemap
_ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8'))
_ix = [x for x in _ix if not x['u'].startswith(('boletin-', 'video-'))]
for a in ART:
    _ix.append({'t': a.get('corto') or a['titulo'], 'u': a['arch'], 'd': a['desc'], 'k': ('video articulo ' if a['es_vid'] else 'boletin articulo ') + re.sub(r'[*\[\]()#>]|\{[\d:]+\}', ' ', a['cuerpo'])[:600], 'y': 'Artículo'})
open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':')))
SEC_PAGS += [a['arch'] for a in ART]
print('artículos del boletín:', len(_ART_U), '· de vídeo:', sum(a['es_vid'] for a in ART), '· vídeos con artículo:', len(_ART_DE), 'de', len(VIDS))
for _v in VIDS:
    if _v['id'] not in _ART_DE: print(f'AVISO articulos: el vídeo {_v["id"]} ({_v["t"]}) no tiene artículo', file=__import__('sys').stderr)
