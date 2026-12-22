# Tanda 4 de las 150 mejoras (bloque E: puntos 41, 42, 46 y 48). Portada mas corta y pagina nueva «La app por dentro».
# Publicada el 22/12/2026 con el OK de Pelayo a la vista previa («Perfecto puedes ponerte con la tanda 4 si», 20:33). La ejecuta interior.py al final,
# justo antes de orto.py, sobre el index.html ya terminado. Con FBE_PORTADA_LARGA=1 no se ejecuta y la portada sale entera, como antes.
# Que hace con la portada ya montada (la variable p):
#   - saca de la portada siete bloques, ENTEROS y sin cambiar una letra, y los pone en la-app-por-dentro.html, en este orden:
#     «Hecha para que lo cumplas», «Los detalles que hacen que sigas», «Y todavia hay mas», «Del recetario, a tu dia»,
#     las guias («No solo te digo que hacer...»), la comparativa y «Que puedes esperar»;
#   - «Pelayo Fernandez Cidon» (#quien) NO se sube a segundo bloque (punto 48): mide 2.100 px en movil y empujaria la app cinco pantallas;
#     lo de «tu, arriba» ya lo hace su foto en la cabecera (22/12/2026). El resto de bloques se queda en su orden;
#   - deja en su sitio «Una semana con la app» con «Pruebalo aqui mismo» detras, y anade un enlace a la pagina nueva.
# No se borra nada: lo que sale de la portada esta en la pagina nueva. La pagina nueva se hace con el mismo documento de la
# portada (mismos estilos y guiones), para que cada bloque se vea y funcione igual.
import re as _rp

_PC_FUERA = ['Hecha para que lo cumplas', 'Los detalles que hacen que sigas', 'Y todavía hay más', 'Del recetario, a tu día',
             'No solo te digo qué hacer. Te explico por qué.', 'No es lo mismo que una app cualquiera', 'Qué puedes esperar']
_PC_PAG = 'la-app-por-dentro.html'
_PC_TIT = 'La app, por dentro'
_PC_SUB = 'Hábitos, detalles, recetario, guías, la comparativa con otras apps y qué puedes esperar.'


def _pc_bloques(doc):
    """Parte el documento en (hasta <main ...> incluido, [bloques de primer nivel de main], desde </main>)."""
    a = doc.index('<main'); a2 = doc.index('>', a) + 1; z = doc.rindex('</main>'); cuerpo = doc[a2:z]
    out = []; prof = 0; ini = 0; fin = 0
    for g in _rp.finditer(r'<(/?)(section|div|aside|nav|header|footer|article)\b[^>]*>', cuerpo):
        if not g.group(1):
            if prof == 0:
                assert not cuerpo[fin:g.start()].strip(), 'portada corta: hay algo suelto entre dos bloques de la portada'
                ini = g.start()
            prof += 1
        else:
            prof -= 1
            if prof == 0: out.append(cuerpo[ini:g.end()]); fin = g.end()
    assert prof == 0 and not cuerpo[fin:].strip(), 'portada corta: la portada no cierra bien sus bloques'
    return doc[:a2], out, doc[z:]


def _pc_tit(b):
    h = _rp.search(r'<h2[^>]*>(.*?)</h2>', b, _rp.S)
    return _rp.sub(r'\s+', ' ', _rp.sub(r'<[^>]+>', '', h.group(1))).strip() if h else ''


def _pc_uno(bl, cond, que):
    r = [b for b in bl if cond(b)]
    assert len(r) == 1, f'portada corta: esperaba un bloque «{que}» y hay {len(r)}'
    return r[0]


_pc_cab, _pc_bl, _pc_pie = _pc_bloques(p)
_pc_mov = [_pc_uno(_pc_bl, lambda b, t=t: _pc_tit(b) == t, t) for t in _PC_FUERA]
_pc_cierre = _pc_uno(_pc_bl, lambda b: b.startswith('<section class="cierre"'), 'cierre')
_pc_resto = [b for b in _pc_bl if b not in _pc_mov]
# el enlace a la pagina nueva, detras de las cifras (que van detras de «Y al otro lado, alguien mirando»)
_PC_ENLACE = ('<section class="mas-app sin-arriba"><div class="in sube"><a class="mas-app-a" href="' + _PC_PAG + '"><span><b>' + _PC_TIT + '</b><small>' + _PC_SUB
              + '</small></span><i aria-hidden="true"></i></a></div></section>')
_pc_i = next(i for i, b in enumerate(_pc_resto) if b.startswith('<section class="lenta cifras"')) + 1
_pc_resto[_pc_i:_pc_i] = [_PC_ENLACE]
# enlaces de la portada a algo que se ha ido: ahora apuntan a la pagina nueva
_pc_ids = set(_rp.findall(r'\bid="([^"]+)"', ''.join(_pc_mov)))
_pc_port = _pc_cab + ' '.join(_pc_resto) + _pc_pie
_pc_port = _rp.sub(r'href="#(' + '|'.join(_rp.escape(i) for i in sorted(_pc_ids)) + r')"', lambda m: f'href="{_PC_PAG}#{m.group(1)}"', _pc_port) if _pc_ids else _pc_port

# Capturas repetidas: la portada pone cada captura de la app una sola vez (data-k) y las repeticiones van vacias (data-de) hasta que
# guion5.js les copia la direccion. Si al repartir los bloques una repeticion se queda sin su original en la misma pagina, se le pone aqui.
def _pc_capturas(doc, entero):
    for n in sorted(set(_rp.findall(r'<img[^>]*data-de="(\d+)"', doc)) - set(_rp.findall(r'<img[^>]*data-k="(\d+)"', doc)), key=int):
        o = _rp.search(r'<img[^>]*?src="([^"]+)"[^>]*?data-k="' + n + '"', entero); assert o, f'portada corta: no encuentro la captura {n}'
        doc, k = _rp.subn(r'src="data:image/gif;base64,[^"]*" data-de="' + n + '"', f'src="{o.group(1)}" data-k="{n}"', doc, count=1); assert k == 1
    return doc


# la pagina nueva: el mismo documento, con una cabecera corta en lugar de la de la portada, los siete bloques y el cierre
_pc_ih = _pc_cab.index('<div role="region" aria-labelledby="titulo" class="hero" id="inicio">'); _pc_im = _pc_cab.index('<main', _pc_ih)
_pc_an = _rp.search(r'<svg class="anillos".*?</svg>', _pc_cab[_pc_ih:_pc_im], _rp.S)
# el parrafo lleva id="sub": el guion de la portada (los botones «¿Que buscas?») lo lee al arrancar y, si falta, se para y deja sin funcionar lo demas
# El video en bucle de la app (22/12/2026, pedido de Pelayo: «Coloca el video en bucle de la app»). Viene de la sesion de la app: la cuenta de muestra
# («Ana Lopez»), sin datos reales, 480 x 1040, 16,7 s, sin sonido. Va en la cabecera, en el mismo marco de movil que las capturas (.m).
# No arranca solo al cargar: el guion lo pone en marcha cuando se ve y lo para cuando deja de verse o se cambia de pestana. Con «reducir movimiento»
# o «sin animaciones» (html.quieto) se queda en el poster hasta que la persona pulsa el boton. El boton esta siempre: es la forma de pararlo.
# No lleva ninguna frase a la vista; lo que dice es para lectores de pantalla (aria-label). Fuente: web-vid/app-bucle.mp4 y .jpg -> vid/.
_PC_VID = ''
if os.path.exists('web-vid/app-bucle.mp4') and os.path.exists('web-vid/app-bucle.jpg'):
    import shutil as _pc_sh
    os.makedirs(f'{SAL}/vid', exist_ok=True)
    for _pc_f in ('app-bucle.mp4', 'app-bucle.jpg'): _pc_sh.copy(f'web-vid/{_pc_f}', f'{SAL}/vid/{_pc_f}')
    _PC_VID = ('<div class="vb" id="vb"><div class="m vb-m"><video class="vb-v" width="480" height="1040" muted loop playsinline preload="none" poster="vid/app-bucle.jpg" disablepictureinpicture disableremoteplayback '
               'aria-label="La app en marcha: el día, la sesión, apuntar una serie, el progreso y las comidas"><source src="vid/app-bucle.mp4" type="video/mp4"></video></div>'
               '<button type="button" class="vb-b" aria-label="Reproducir el vídeo de la app"><svg class="vb-r" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'
               '<svg class="vb-p" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z"/></svg></button></div>'
               "<script>(function(){var C=document.getElementById('vb');if(!C)return;var v=C.querySelector('video'),b=C.querySelector('button'),R=document.documentElement,"
               "mq=window.matchMedia?matchMedia('(prefers-reduced-motion: reduce)'):null,quiere=null,ve=false;"
               "function quieto(){return R.classList.contains('quieto')||!!(mq&&mq.matches)}"
               "function pinta(){var p=!v.paused;C.classList.toggle('vb-on',p);b.setAttribute('aria-label',p?'Pausar el vídeo de la app':'Reproducir el vídeo de la app')}"
               "function decide(){var si=ve&&!document.hidden&&(quiere===null?!quieto():quiere);if(si){var r=v.play();if(r&&r.catch)r.catch(function(){})}else v.pause()}"
               "b.addEventListener('click',function(){quiere=v.paused;if(quiere)ve=true;decide()});v.addEventListener('play',pinta);v.addEventListener('pause',pinta);"
               "if('IntersectionObserver' in window)new IntersectionObserver(function(es){ve=es[es.length-1].isIntersecting;decide()},{threshold:.35}).observe(v);"
               "document.addEventListener('visibilitychange',decide);if(mq&&mq.addEventListener)mq.addEventListener('change',decide);"
               "if(window.MutationObserver)new MutationObserver(decide).observe(R,{attributes:true,attributeFilter:['class']});pinta()})();</script>")
_PC_HERO = ('<div role="region" aria-labelledby="titulo" class="hero mini t-app' + (' foto' if _PC_VID else '') + '" id="inicio">' + (_pc_an.group(0) if _pc_an else '') + '<div class="in"><div class="txt"><span class="miga"><a href="./">Inicio</a> / '
            + 'La app por dentro</span><h1 id="titulo">' + _PC_TIT + '.</h1><p class="sub" id="sub">' + _PC_SUB + '</p><div class="cta"><a class="btn claro" href="pedir-plaza.html">Pedir plaza</a></div></div>' + _PC_VID + '</div></div>\n')
_pc_doc = _pc_cab[:_pc_ih] + _PC_HERO + _pc_cab[_pc_im:] + ' '.join(_pc_mov + [_pc_cierre]) + _pc_pie
_pc_url = WEB + _PC_PAG
_pc_doc = _rp.sub(r'<title>.*?</title>', '<title>La app por dentro · FBE</title>', _pc_doc, count=1, flags=_rp.S)
_pc_doc = _rp.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + 'La app de FBE por dentro: hábitos, detalles, recetario, guías, la comparativa con otras apps y qué puedes esperar.' + m.group(2), _pc_doc, count=1)
_pc_doc = _rp.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + _pc_url + m.group(2), _pc_doc, count=1)
_pc_doc = _rp.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m: m.group(1) + _pc_url + m.group(2), _pc_doc, count=1)
_pc_doc = _rp.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + 'La app por dentro · FBE' + m.group(2), _pc_doc, count=1)
_pc_doc = _rp.sub(r'<link rel="alternate" hreflang="[^"]*"[^>]*>', '', _pc_doc)                      # las equivalencias de idioma son de la portada
_pc_doc = _rp.sub(r'<script type="application/ld\+json">.*?</script>', '', _pc_doc, flags=_rp.S)    # los datos para buscadores (dudas, organizacion) son de la portada
_pc_doc = _rp.sub(r'<link rel="preload" as="image" href="img/foto-pelayo-ancha\.webp"[^>]*>', '', _pc_doc)
_pc_doc = _pc_doc.replace('<a class="salto" href="#semana">', '<a class="salto" href="#contenido">')   # «Saltar al contenido» de la portada va a #semana, que aqui no esta
for _pc_h in sorted(set(h for h in _rp.findall(r'href="#([\w-]+)"', _pc_doc) if f'id="{h}"' not in _pc_doc)): _pc_doc = _pc_doc.replace(f'href="#{_pc_h}"', f'href="./#{_pc_h}"')   # lo que sigue en la portada
_pc_doc = _pc_doc.replace('data-umami-event-desde="index"', 'data-umami-event-desde="la-app-por-dentro"')   # los clics en Pedir plaza cuentan desde esta pagina
_pc_doc = _rp.sub(r'<a href="' + _rp.escape(_PC_PAG) + r'"(?![^>]*aria-current)', f'<a href="{_PC_PAG}" aria-current="page"', _pc_doc)
open(f'{SAL}/{_PC_PAG}', 'w', encoding='utf-8').write(_pc_capturas(_pc_doc, p))
p = _pc_capturas(_pc_port, p)
# mapa del sitio y buscador: los dos se escriben antes, con la portada entera
_pc_sm = open(f'{SAL}/sitemap.xml', encoding='utf-8').read()
if _pc_url not in _pc_sm: open(f'{SAL}/sitemap.xml', 'w', encoding='utf-8').write(_pc_sm.replace('</urlset>', f'  <url><loc>{_pc_url}</loc></url>\n</urlset>'))
import json as _pj
_pc_ix = _pj.load(open(f'{SAL}/buscar.json', encoding='utf-8')); _pc_ini = [x for x in _pc_ix if x.get('u') == 'index.html']; assert len(_pc_ini) == 1, 'portada corta: no encuentro la portada en el buscador'
for _pc_t in _PC_FUERA: _pc_ini[0]['k'] = _rp.sub(r'\s+', ' ', _pc_ini[0].get('k', '').replace(_pc_t, ' ')).strip()   # lo que ya no esta en la portada no se busca en ella
_pc_ix = [x for x in _pc_ix if x.get('u') != _PC_PAG]
_pc_ix.insert(_pc_ix.index(_pc_ini[0]) + 1, {'t': 'La app por dentro', 'u': _PC_PAG, 'd': 'La app de FBE por dentro: hábitos, detalles, recetario, guías, la comparativa con otras apps y qué puedes esperar.', 'k': _PC_TIT + '. ' + ' '.join(_PC_FUERA), 'y': _pc_ini[0].get('y', 'Página')})
open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(_pj.dumps(_pc_ix, ensure_ascii=False, separators=(',', ':')))
print('portada corta:', len(_pc_bl), 'bloques ->', len(_pc_resto), 'en la portada y', len(_pc_mov), 'en', _PC_PAG)
