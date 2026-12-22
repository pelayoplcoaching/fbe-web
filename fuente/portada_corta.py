# Tanda 4 de las 150 mejoras (bloque E: puntos 41, 42, 46 y 48). Portada mas corta y pagina nueva «La app por dentro».
# SOLO se ejecuta con FBE_PORTADA_CORTA=1 (ver el final de interior.py, justo antes de orto.py), sobre el index.html ya terminado. Sin esa variable la web
# sale como siempre: esta pendiente del visto bueno de Pelayo sobre la vista previa.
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
_PC_HERO = ('<div role="region" aria-labelledby="titulo" class="hero mini t-app" id="inicio">' + (_pc_an.group(0) if _pc_an else '') + '<div class="in"><div class="txt"><span class="miga"><a href="./">Inicio</a> / '
            + 'La app por dentro</span><h1 id="titulo">' + _PC_TIT + '.</h1><p class="sub" id="sub">' + _PC_SUB + '</p><div class="cta"><a class="btn claro" href="pedir-plaza.html">Pedir plaza</a></div></div></div></div>\n')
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
print('portada corta:', len(_pc_bl), 'bloques ->', len(_pc_resto), 'en la portada y', len(_pc_mov), 'en', _PC_PAG)
