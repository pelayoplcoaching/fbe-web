# Ortotipografia (punto 27 de las 150 mejoras, 22/12/2026). Lo ejecuta interior.py al final, sobre las paginas ya escritas.
# Que hace: en el texto corrido de <main>, une cada cifra con su unidad («12 kg», «30-50 %», «1,6 g/kg») dentro de <x-nb>,
# para que no se partan en dos lineas y el espacio entre las dos sea fino (equi.css: x-nb). NO cambia ningun caracter:
# el texto que se lee, se copia, se busca o se escucha es el mismo de antes; solo se anade la etiqueta alrededor.
# Que NO hace, a proposito:
#   - comillas y rayas: las que no son « » vienen de titulos de video (van «tal cual») y de boletines (manda lo enviado);
#   - lineas que acaban en «de» o «y»: ya lo cuida text-wrap (balance/pretty) en titulos y parrafos (bella.css).
# Donde entra: texto cuyo padre directo es p, li, td, dd, figcaption, blockquote, o un strong/em/b/a dentro de uno de ellos.
# Donde no: fuera de <main>; dentro de script, style, svg, formularios, botones, etiquetas, resultados de herramientas
# (.tool-res, aria-live, role="status") o de un parrafo, lista o tabla con id (los rellena un guion), y donde ya hay un espacio duro.
import glob as _gl, os as _os, re as _r

_UNI = r'(?:kg|g|mg|ml|cm|mm|km|m|s|min|h|kcal|mmHg|lpm|%|€)'
_NUM = r'\d[\d.,]*'
# cifra (o intervalo «30-50», «0,8–1») + espacio normal + unidad (+ «/kg», «/dia»...). No toca lo que ya lleva espacio duro.
_PAT = _r.compile(r'(?<![\w.,/-])(' + _NUM + r'(?:\s?[-–]\s?' + _NUM + r')?) (' + _UNI + r'(?:/(?:kg|día|dia|d|h|min|sem|semana))?)(?![\w/])')
_PADRES = {'p', 'li', 'td', 'dd', 'figcaption', 'blockquote'}
_EN_LINEA = {'strong', 'em', 'b', 'a'}
_CON_ID = {'p', 'li', 'td', 'dd', 'figcaption', 'blockquote', 'strong', 'em', 'b', 'a', 'span', 'ul', 'ol', 'dl', 'table', 'tbody'}
_FUERA = {'script', 'style', 'svg', 'textarea', 'select', 'option', 'button', 'label', 'form', 'code', 'pre', 'template', 'x-nb', 'summary', 'output', 'time'}
_VACIAS = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr', 'path', 'circle', 'rect', 'line', 'use', 'polyline', 'polygon', 'ellipse', 'stop'}
_TROZO = _r.compile(r'(<!--.*?-->|<[^>]+>)', _r.S)
_ETI = _r.compile(r'<(/?)([a-zA-Z][\w-]*)([^>]*?)(/?)>$', _r.S)


def _orto(html):
    """Devuelve (html nuevo, cuantas cifras ha unido). Solo trabaja dentro de <main>."""
    a = html.find('<main'); z = html.rfind('</main>')
    if a < 0 or z < 0: return html, 0
    cab, cuerpo, pie = html[:a], html[a:z], html[z:]
    pila = []; sal = []; n = 0   # pila de (etiqueta, vetado)
    for t in _TROZO.split(cuerpo):
        if not t: continue
        if t.startswith('<'):
            sal.append(t); m = _ETI.match(t)
            if not m or t.startswith('<!--'): continue
            cierra, nom, atr, auto = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
            if cierra:
                for i in range(len(pila) - 1, -1, -1):
                    if pila[i][0] == nom: del pila[i:]; break
            elif nom not in _VACIAS and not auto:
                vet = (pila[-1][1] if pila else False) or nom in _FUERA or bool(_r.search(r'(?:^|\s)(?:aria-live|contenteditable|hidden)(?:=|\s|$)|role="(?:status|alert|timer|log)"', atr)) or bool(_r.search(r'class="[^"]*\b(?:tool-res|tool-form|oculto)\b', atr))
                # con id: lo rellena o lo cambia un guion (parrafos de resultado, listas, tablas). Los contenedores grandes con id (main, section, div) no vetan.
                vet = vet or (nom in _CON_ID and bool(_r.search(r'(?:^|\s)id=', atr)))
                pila.append((nom, vet))
            continue
        if not pila or pila[-1][1] or ' ' not in t: sal.append(t); continue
        padre = pila[-1][0]
        vale = padre in _PADRES or (padre in _EN_LINEA and any(x[0] in _PADRES for x in pila[:-1]))
        if not vale: sal.append(t); continue
        nuevo, k = _PAT.subn(r'<x-nb>\1 \2</x-nb>', t); n += k; sal.append(nuevo)
    return cab + ''.join(sal) + pie, n


def _texto(h): return _r.sub(r'</?x-nb>', '', h)


_tot = 0; _pag = 0
for _f in sorted(_gl.glob(f'{SAL}/*.html')):
    _t = open(_f, encoding='utf-8').read()
    if '<x-nb>' in _t: continue   # ya pasada (no deberia: las paginas se escriben de nuevo en cada generacion)
    _n, _k = _orto(_t)
    if not _k: continue
    assert _texto(_n) == _t, f'orto: {_os.path.basename(_f)} cambiaria algo mas que la etiqueta'   # red de seguridad: sin la etiqueta, la pagina es identica
    open(_f, 'w', encoding='utf-8').write(_n); _tot += _k; _pag += 1
print(f'ortotipografia: {_tot} cifras unidas a su unidad en {_pag} paginas')
