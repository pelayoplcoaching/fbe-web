#!/usr/bin/env python3
"""Capa «vanguardia» de las landings de las guías de vídeo (22/12/2026): 100 mejoras de aspecto por landing, estilo futurista.
No toca el texto: añade una hoja de estilos (vanguardia.css) y unos adornos sin texto (aria-hidden) en el fondo, la cabecera,
cada sección y la cita.

  import vanguardia; vanguardia.pon(carpeta)     # al final del landing.py de cada guía: deja la landing con la capa puesta
  python3 vanguardia.py cuenta <carpeta> [detalle]  # cuántas mejoras de la lista tocan a esa landing
  FBE_VANGUARDIA=0 -> pon() no hace nada (sale la landing de antes)
"""
import os, re, shutil, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
MARCA = '<link rel="stylesheet" href="vanguardia.css">'

ORBITA = ('<svg class="vg-orb" viewBox="0 0 400 400"><circle class="a" cx="200" cy="200" r="190" stroke-dasharray="5 7"/><circle class="b" cx="200" cy="200" r="142"/>'
          '<circle class="a" cx="200" cy="200" r="96" stroke-dasharray="2 9"/><g class="sat"><circle class="h" cx="65.6" cy="334.4" r="9"/><circle class="o" cx="65.6" cy="334.4" r="4"/></g></svg>')
FONDO = ('<div class="vg-fondo" aria-hidden="true"><i class="vg-rej"></i><i class="vg-l1"></i><i class="vg-l2"></i>' + ORBITA +
         '<i class="vg-ca"></i><i class="vg-n1"></i><i class="vg-n2"></i><i class="vg-rg"></i><i class="vg-x1"></i><i class="vg-x2"></i></div>')
CABECERA = ('<span class="vg-h" aria-hidden="true">'
            '<svg class="vg-ho" viewBox="0 0 400 400"><circle class="a" cx="200" cy="200" r="190" stroke-dasharray="4 8"/><circle class="b" cx="200" cy="200" r="150"/><circle class="a" cx="200" cy="200" r="110" stroke-dasharray="1 7"/><circle class="o" cx="93.9" cy="306.1" r="4"/></svg>'
            '<svg class="vg-hd" viewBox="0 0 200 200"><circle class="a" cx="100" cy="100" r="92" stroke-dasharray="3 6"/><circle class="t" cx="100" cy="100" r="78" stroke-width="8" stroke-dasharray="1 19.42"/><circle class="a" cx="100" cy="100" r="60"/></svg>'
            '<i class="vg-hr"></i><i class="vg-hm"></i><i class="vg-hz"></i><i class="vg-he"></i><i class="vg-hb"></i><i class="vg-hi"></i><i class="vg-hf"></i><i class="vg-hx"></i></span>')
def seccion(k, n):
    return (f'<span class="vg-s" aria-hidden="true" style="--k:{k};--n:{n};--g:{(k * 37) % 360}deg"><i class="vg-sl"></i><i class="vg-sd"></i><i class="vg-sr"></i><i class="vg-si"></i>'
            '<svg class="vg-sa" viewBox="0 0 200 200"><circle class="a" cx="100" cy="100" r="94" stroke-dasharray="3 7"/><circle class="t" cx="100" cy="100" r="80" stroke-width="7" stroke-dasharray="1 19.94"/><circle class="b" cx="100" cy="100" r="62"/><circle class="o" cx="100" cy="6" r="3.2"/></svg>'
            '<i class="vg-sx"></i></span>')
CITA = '<i class="vg-esq" aria-hidden="true"></i>'

def aplica(h):
    """Devuelve el HTML de la landing con la capa puesta. No cambia ni una letra del texto."""
    if MARCA in h: return h
    a = '<link rel="stylesheet" href="extra.css">'; assert h.count(a) == 1; h = h.replace(a, a + '\n' + MARCA)
    m = re.search(r'<body[^>]*>', h); assert m; h = h[:m.end()] + '\n' + FONDO + h[m.end():]
    a = '<section class="fbe-hero">'; assert h.count(a) == 1; i = h.index(a); j = h.index('</section>', i); h = h[:j] + CABECERA + '\n' + h[j:]
    a = '<section class="fbe-sec">'; n = h.count(a); assert n >= 6, n; pos = 0
    for k in range(n):
        i = h.index(a, pos); j = h.index('</section>', i); ins = seccion(k, n) + '\n'; h = h[:j] + ins + h[j:]; pos = j + len(ins)
    a = '<div class="fbe-quote">'; assert h.count(a) == 1; h = h.replace(a, a + CITA)
    return h

def pon(carpeta):
    """Pone la capa en <carpeta>/index.html y deja a su lado vanguardia.css."""
    if os.environ.get('FBE_VANGUARDIA') == '0': return
    f = os.path.join(carpeta, 'index.html'); h = open(f, encoding='utf-8').read()
    open(f, 'w', encoding='utf-8').write(aplica(h)); shutil.copy(os.path.join(AQUI, 'vanguardia.css'), os.path.join(carpeta, 'vanguardia.css'))

# La lista: (mejora, selector que tiene que existir en la landing para que cuente).
L = [
 # A. fondo de la página
 ('Rejilla técnica fija al fondo, que se desvanece', '.vg-fondo .vg-rej'), ('Luz violeta arriba a la derecha', '.vg-fondo .vg-l1'), ('Luz dorada abajo a la izquierda', '.vg-fondo .vg-l2'),
 ('Órbita de trazos al fondo', '.vg-orb .a'), ('Órbita fina concéntrica', '.vg-orb .b'), ('Satélite de oro en la órbita', '.vg-orb .sat'), ('Carril vertical en el margen izquierdo', '.vg-fondo .vg-ca'),
 ('Nodo en anillo sobre el carril', '.vg-fondo .vg-n1'), ('Rombo de oro sobre el carril', '.vg-fondo .vg-n2'), ('Regla de marcas en el margen derecho', '.vg-fondo .vg-rg'), ('Cruces de registro en los márgenes', '.vg-fondo .vg-x1'),
 ('Selección de texto en morado', 'body'), ('Barra de desplazamiento fina en morado (ordenador)', 'body'),
 # B. barras fijas
 ('Carril de la barra de lectura con marcas de regla', '.fx-prog'), ('Barra de lectura de morado a oro', '.fx-prog i'), ('Barra superior con filo de neón de morado a oro', '.fx-top'),
 ('Botón de la barra superior con aro', '.fx-top .fx-cta'), ('Botón fijo del móvil con filo de luz y aro', '.fx-bot .fx-cta'),
 # C. cabecera
 ('Órbitas de trazos en la esquina de la cabecera', '.vg-h .vg-ho'), ('Dial de marcas en la esquina inferior', '.vg-h .vg-hd'), ('Regla de marcas en el borde superior', '.vg-h .vg-hr'), ('Matriz de puntos', '.vg-h .vg-hm'),
 ('Pestaña de rayas diagonales', '.vg-h .vg-hz'), ('Tres cuadraditos de estado', '.vg-h .vg-he'), ('Código de barras decorativo', '.vg-h .vg-hb'), ('Indicador de bloques al pie de la cabecera', '.vg-h .vg-hi'),
 ('Filo de luz inferior de morado a oro', '.vg-h .vg-hf'), ('Cruz de registro en la cabecera', '.vg-h .vg-hx'), ('Sombra dura bajo la cabecera', '.fbe-hero'), ('Logotipo con doble aro', '.fbe-brand img'),
 ('Trazo de luz bajo el nombre de la marca', '.fbe-brand'), ('Sello «Guía gratuita» con sombra dura', '.fbe-hero .fbe-pill'), ('Rombo de oro en la línea de la cabecera', '.fbe-hero__top'),
 ('Etiqueta con sombra dura', '.fbe-hero .fbe-eyebrow'), ('Línea de luz tras la etiqueta', '.fbe-hero .fbe-eyebrow'), ('Titular con halo de luz', '.fbe-hero h1'), ('Rombo de oro junto al titular', '.fbe-hero h1'),
 ('Cápsula del titular con sombra dura', '.fbe-hero h1 em'), ('Filo de luz en la cápsula del titular', '.fbe-hero h1 em'), ('Filete de oro junto a la entradilla', '.fbe-hero__sub'),
 ('Filo lateral morado en los puntos de la lista', '.fbe-checks li'), ('Sombra dura en los puntos de la lista', '.fbe-checks li'), ('Esquinera en los puntos de la lista', '.fbe-checks li'), ('Marcas de la lista con halo', '.fbe-checks li'),
 ('Botón con doble aro y sombra dura', '.fbe-hero__cta .fbe-btn'), ('Barras de señal junto a la nota del botón', '.fbe-hero__note'), ('Portada con marco de trazos', '.fbe-shot__a'), ('Portada con sombra dura', '.fbe-shot__a'),
 ('Página de detrás con filo de oro', '.fbe-shot__b'), ('Fichas flotantes con sombra dura', '.fbe-float'), ('Antena con punto de oro en las fichas flotantes', '.fbe-float'),
 # D. formulario
 ('Líneas de luz a los lados del rótulo', '.fbe-formintro .fbe-eyebrow'), ('Órbita de trazos en la flecha', '.fbe-arrow'),
 ('Satélite de oro en la flecha', '.fbe-arrow'), ('Esquineras de visor en la tarjeta del formulario', '.fbe-form'), ('Sombra dura en la tarjeta del formulario', '.fbe-form'), ('Pestaña de rayas diagonales en la tarjeta', '.fbe-form'),
 ('Rombo delante del rótulo de cada campo', '.cc-form label'), ('Campos con filo lateral morado', '.cc-form input[type=email]'), ('Campos con sombra dura', '.cc-form input[type=email]'), ('Botón del formulario con sombra dura', '.cc-form .fbe-btn'),
 ('Línea de trazos que une los sellos', '.fbe-trust'), ('Sellos con sombra dura', '.fbe-trust li'), ('Filete de luz sobre el texto legal', '.fbe-legal'),
 # E. secciones
 ('Línea de luz que abre cada sección', '.vg-s .vg-sl'), ('Rombo al inicio de la línea', '.vg-s .vg-sd'), ('Regla de marcas bajo la línea', '.vg-s .vg-sr'), ('Indicador de sección en bloques, con el actual en oro', '.vg-s .vg-si'),
 ('Dial de trazos tras la cabecera de sección', '.vg-s .vg-sa'), ('Punto de oro en el dial, distinto en cada sección', '.vg-s .vg-sa .o'), ('Cruz de registro en la esquina de cada sección', '.vg-s .vg-sx'),
 ('Línea de luz bajo la etiqueta', '.fbe-sec__head .fbe-eyebrow'), ('Punto de la etiqueta con anillo', '.fbe-sec__head .fbe-eyebrow svg'), ('Rombo de oro junto al titular, sobre el carril', '.fbe-sec__head h2'),
 ('Nodo de oro al inicio del trazo del titular', '.fbe-sec__head h2'), ('Filete lateral en la entradilla', '.fbe-sec__head p'), ('Filete de trazos sobre las notas', '.fbe-note'),
 # F. ilustraciones
 ('Marco de trazos alrededor de las ilustraciones', '.fbe-ban'), ('Sombra dura bajo las ilustraciones', '.fbe-ban'), ('Iconos con doble aro', '.cc-ico'), ('Iconos con sombra dura', '.cc-ico'),
 ('Foto de «Cómo se usa» con marco de trazos', '.fbe-use .fbe-pic'), ('Foto de «Cómo se usa» con sombra dura', '.fbe-use .fbe-pic'), ('Hoja de la guía con filo de oro', '.cc-hoja'),
 # H. fichas
 ('Sombra dura en las fichas', '.fbe-wk>li'), ('Esquinera en las fichas', '.fbe-wk>li'), ('Rombo delante del título de cada ficha', '.fbe-wk>li h3'), ('Línea de luz bajo el rótulo de cada ficha', '.fbe-wk__k'),
 ('Casillas con sombra dura', '.fbe-wk__k i'), ('Datos de las fichas con filo lateral', '.fbe-wk>li b'), ('Datos de las fichas con sombra dura', '.fbe-wk>li b'), ('Cifras de las fichas con halo', '.fbe-wk>li b u'),
 # I. cifras
 ('Sombra dura en las tarjetas de cifras', '.fbe-stat'), ('Esquinera en las tarjetas de cifras', '.fbe-stat'), ('Trazo de oro bajo cada cifra', '.fbe-stat__n'), ('Rombo junto al rótulo de cada cifra', '.fbe-stat__l'),
 ('Marcas de regla sobre la fuente de cada cifra', '.fbe-stat__src'),
 # J. comparación
 ('Sombra dura en la tarjeta de la comparación', '.fbe-curve'), ('Esquineras de visor en la tarjeta de la comparación', '.fbe-curve'), ('Regla de marcas en el borde inferior de la tarjeta', '.fbe-curve'),
 ('Miniatura con órbita de trazos', '.fbe-tile'), ('Filete de oro junto al titular de la comparación', '.fbe-curve h3'), ('Esquema con marco de trazos', '.fbe-curve svg'),
 # K. índice
 ('Sombra dura en las filas del índice', '.fbe-index li'), ('Esquinera en las filas del índice', '.fbe-index li'), ('Números del índice con sombra dura', '.fbe-index li b'), ('Páginas del índice con filo de oro', '.fbe-index li i'),
 ('Línea de trazos que une las filas del índice', '.fbe-index li'),
 # L. panel de pasos y datos
 ('Sombra dura en el panel de pasos', '.fbe-day'), ('Rombo de oro en la cabecera del panel', '.fbe-day__h'), ('Regla de marcas en la cabecera del panel', '.fbe-day__h'), ('Números del panel con aro', '.fbe-day li'),
 ('Sombra dura en los datos', '.fbe-specs span'), ('Esquinera en los datos', '.fbe-specs span'), ('Cifras de los datos con halo', '.fbe-specs b'),
 ('Dibujo con sombra dura', '.cc-dib'), ('Esquinera en el dibujo', '.cc-dib'), ('Casillas de médico con sombra dura', '.cc-cinco li'), ('Esquinera en las casillas de médico', '.cc-cinco li'), ('Números de las casillas de médico con aro', '.cc-cinco li'),
 # M. cómo se usa
 ('Sombra dura en los pasos', '.fbe-steps li'), ('Esquinera en los pasos', '.fbe-steps:not(.fbe-steps--3) li'), ('Números de los pasos con sombra dura', '.fbe-steps li b'),
 # N. para quién es
 ('Sombra dura en «Es para ti si…»', '.fbe-fit--yes'), ('Esquinera en «Es para ti si…»', '.fbe-fit--yes'), ('Sombra dura morada en «Lo que no es»', '.fbe-fit--no'), ('Filo de oro en «Lo que no es»', '.fbe-fit--no'),
 ('Rombo de oro junto a los títulos', '.fbe-fit h3'), ('Sombra dura en el aviso de médico', '.fbe-warn'), ('Esquinera en el aviso de médico', '.fbe-warn'), ('Cruz del aviso con aro', '.fbe-warn'),
 # O. cita
 ('Sombra dura en la cita', '.fbe-quote'), ('Esquineras de visor en la cita', '.fbe-quote .vg-esq'), ('Regla de marcas en el borde inferior de la cita', '.fbe-quote .vg-esq'), ('Comillas en oro', '.fbe-quote span'),
 ('Frase de la cita con halo de luz', '.fbe-quote p'), ('Línea de oro sobre la firma', '.fbe-quote footer'),
 # P. autor
 ('Sombra dura en la tarjeta del autor', '.fbe-author'), ('Esquinera en la tarjeta del autor', '.fbe-author'), ('Foto con órbita de trazos', '.fbe-author img'), ('Trazo de oro sobre el nombre', '.fbe-author h3'),
 ('Línea de luz bajo el cargo', '.fbe-role'), ('Enlace al canal con subrayado de morado a oro', '.fbe-link'),
 # Q. referencias y preguntas
 ('Sombra dura en las referencias', '.fbe-refs li'), ('Esquinera en las referencias', '.fbe-refs li'), ('Números de referencia con sombra dura', '.fbe-refs li'), ('Enlaces DOI con filo lateral', '.fbe-refs a'),
 ('Enlaces DOI con sombra dura', '.fbe-refs a'), ('Sombra dura en las preguntas', '.fbe-faq details'), ('Rombo delante de cada pregunta', '.fbe-faq summary'), ('Botón de abrir con aro', '.fbe-faq summary'),
 ('Filete de oro junto a la respuesta', '.fbe-faq details p'),
 # R. cierre y pie
 ('Sombra dura en el cierre', '.fbe-final'), ('Esquineras de visor en el cierre', '.fbe-final'), ('Regla de marcas en el borde inferior del cierre', '.fbe-final'), ('Ilustración del cierre con órbita de trazos', '.fbe-final .fbe-pic'),
 ('Ilustración del cierre con aro de oro', '.fbe-final .fbe-pic'), ('Trazo de oro sobre el titular del cierre', '.fbe-final h2'), ('Frase del cierre con halo de luz', '.fbe-final p'), ('Botón del cierre con sombra dura', '.fbe-final .fbe-btn'),
 ('Línea del pie de morado a oro', '.fbe-foot'), ('Rombo de oro al inicio de la línea del pie', '.fbe-foot'), ('Bloques de cierre junto a la línea del pie', '.fbe-foot'),
]

# ---- Landings sin generador: guia-mes-a-mes (27/12/2026) y guia-primeras-semanas (3/1/2027). Se hicieron a mano, asi que la capa
# se les pone una vez con `python3 vanguardia.py fija` (si ya la llevan, no las toca). Cada una suma a la hoja comun sus hojas propias.
FIJAS = {'guia-mes-a-mes': ('mas-mes-a-mes.css', 'mas-gracias.css'), 'guia-primeras-semanas': ('mas-primeras-semanas.css', 'mas-gracias.css')}

def aplica_gracias(h):
    """La pagina de gracias de esas landings: la hoja y el fondo fijo. No cambia ni una letra del texto."""
    if MARCA in h: return h
    a = '<link rel="stylesheet" href="extra.css">'; assert h.count(a) == 1; h = h.replace(a, a + '\n' + MARCA)
    m = re.search(r'<body[^>]*>', h); assert m; return h[:m.end()] + '\n' + FONDO + h[m.end():]

def pon_fija(carpeta):
    """Pone la capa en index.html y en gracias.html de una landing sin generador y escribe su vanguardia.css (la comun + las suyas)."""
    nombre = os.path.basename(carpeta.rstrip('/'))
    for f, fn in (('index.html', aplica), ('gracias.html', aplica_gracias)):
        r = os.path.join(carpeta, f); h = open(r, encoding='utf-8').read(); n = fn(h)
        if n != h: open(r, 'w', encoding='utf-8').write(n)
    css = ''.join(open(os.path.join(AQUI, x), encoding='utf-8').read().rstrip('\n') + '\n' for x in ('vanguardia.css',) + FIJAS[nombre])
    open(os.path.join(carpeta, 'vanguardia.css'), 'w', encoding='utf-8').write(css)

# Lo propio de cada una (mas-<nombre>.css): solo piezas nuevas; lo que solo adapta una mejora de la lista comun no se cuenta otra vez.
L_MAS = {
 'guia-mes-a-mes': [
  ('Esquineras de visor en la cabecera oscura', '.fbe-hero .vg-h'),
  ('Sombra dura en cada tramo del calendario', '.fbe-tl>li'), ('Borde t\u00e9cnico lila en los tramos', '.fbe-tl>li'), ('\u00daltimo tramo con sombra dura de oro', '.fbe-tl>li'),
  ('N\u00famero de cada tramo en trazo hueco', '.fbe-tl>li'), ('P\u00edldora de fechas con aro y sombra dura', '.fbe-tl__k'), ('Esquinera en cada tramo', '.fbe-tl__k'),
  ('Rombo de oro delante del t\u00edtulo de cada tramo', '.fbe-tl h3'), ('Marca de regla delante de \u00abNotas\u00bb y \u00abEs\u00bb', '.fbe-tl dt'),
  ('Fila \u00abToca\u00bb con borde de trazos y sombra dura', '.fbe-tl dl div'), ('Carril del calendario con remate de oro (m\u00f3vil)', '.fbe-tl'), ('Nodos del carril con aro, el \u00faltimo de oro (m\u00f3vil)', '.fbe-tl>li'),
 ],
 'guia-primeras-semanas': [  # el bloque de FBE Esencial, que la pagina ensena del 3/1 al 10/1/2027
  ('FBE Esencial: tarjeta con aro y sombra dura', '.fbe-esen__card'), ('FBE Esencial: esquineras de visor', '.fbe-esen__card'), ('FBE Esencial: regla de marcas al pie', '.fbe-esen__card'),
  ('FBE Esencial: m\u00f3vil con doble aro y sombra dura', '.fbe-esen__tel'), ('FBE Esencial: l\u00ednea de luz tras la etiqueta', '.fbe-esen .fbe-eyebrow'), ('FBE Esencial: rombo de oro en el titular', '.fbe-esen h2'),
  ('FBE Esencial: filete de oro junto a las fechas', '.fbe-esen .fbe-esen__fecha'), ('FBE Esencial: bot\u00f3n con sombra dura', '.fbe-esen .fbe-btn'),
 ],
}

def cuenta(carpeta):
    from bs4 import BeautifulSoup
    s = BeautifulSoup(open(os.path.join(carpeta, 'index.html'), encoding='utf-8').read(), 'html.parser')
    return [(n, sel) for n, sel in L + L_MAS.get(os.path.basename(carpeta.rstrip('/')), []) if s.select_one(sel)]

if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'cuenta':
        ok = cuenta(sys.argv[2]); print(os.path.basename(sys.argv[2].rstrip('/')), '·', len(ok), 'mejoras de', len(L))
        if 'detalle' in sys.argv: print('\n'.join(f'{i:3d}. {n}' for i, (n, _) in enumerate(ok, 1)))
    elif len(sys.argv) > 1 and sys.argv[1] == 'fija':
        raiz = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
        for c in (sys.argv[2:] or FIJAS):
            pon_fija(os.path.join(raiz, c)); print(c, '\u00b7', len(cuenta(os.path.join(raiz, c))), 'mejoras')
    else: print(__doc__)
