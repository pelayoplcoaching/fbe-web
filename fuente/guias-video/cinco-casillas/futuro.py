#!/usr/bin/env python3
"""Capa «futuro» de las guias en PDF (22/12/2026): 50 mejoras visuales por pagina, estilo futurista, sin tocar el texto.
build.py la aplica con futuro.aplica(html). Solo anade pintura (futuro.css) y un bloque de adornos sin texto en cada pagina.
python3 futuro.py cuenta <guia.html>         -> cuantas mejoras del catalogo tocan a cada pagina
python3 futuro.py texto <antes.pdf> <despues.pdf>  -> comprueba que el texto y el numero de paginas son los mismos
GUIA_DISENO=1 python3 build.py               -> pinta la guia con el diseno de antes"""
import asyncio, os, re, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
TOTAL = 11
# la rejilla se desvanece linea a linea (opacidad fija por trazo): asi no hace falta un velo con transparencia encima
REJ = ''.join(f'<path d="M{x} 0V92" stroke-opacity="{0.13 * (1 - k / 22) ** 1.3:.3f}"/>' for k, x in enumerate(range(208, 59, -7))) + ''.join(f'<path d="M60 {y}H210" stroke-opacity="{0.13 * (1 - k / 13) ** 1.3:.3f}"/>' for k, y in enumerate(range(3, 92, 7)))
SV1 = f'<svg viewBox="0 0 210 297"><g class="gr">{REJ}</g></svg>'
def sv2(n):
    """Reglas, puntos, barras, cruces y el indicador de pagina: todo trazos, sin texto."""
    return ('<svg viewBox="0 0 210 297">'
            '<path class="f2" d="M0 0h7L0 7zM210 297h-7l7-7z"/>'
            '<circle class="ob" cx="198" cy="14" r="46" stroke-width=".5" stroke-dasharray="1.7 1.3"/><circle class="ob2" cx="198" cy="14" r="34" stroke-width=".3"/><circle class="oh" cx="204" cy="59.6" r="1.75"/><circle class="o" cx="204" cy="59.6" r="1.05"/>'
            '<circle class="ob" cx="0" cy="297" r="30" stroke-width=".45" stroke-dasharray="1.7 1.3"/><circle class="ob2" cx="0" cy="297" r="22" stroke-width=".3"/><circle class="t2" cx="6.4" cy="249.7" r="1.7" stroke-width=".3"/><circle class="o" cx="6.4" cy="249.7" r=".5"/>'
            '<circle class="ob zc" cx="185" cy="25" r="97" stroke-width=".5" stroke-dasharray="2 1.6"/>'
            '<line class="t" x1="130" y1="2.2" x2="182" y2="2.2" stroke-width="1.6" stroke-dasharray=".3 1.7"/><line class="t" x1="28" y1="294.2" x2="80" y2="294.2" stroke-width="1.6" stroke-dasharray=".3 1.7"/>'
            '<path class="t2" d="M5.5 13.2V18.3M6.7 13.2V18.3M7.9 13.2V18.3" stroke-width=".62" stroke-linecap="round" stroke-dasharray="0 1.2"/>'
            '<clipPath id="hzc"><rect x="201.8" y="12.6" width="3.6" height="9" rx=".8"/></clipPath><g clip-path="url(#hzc)"><rect class="n" x="201.8" y="12.6" width="3.6" height="9"/><path class="os" d="M200.6 14.6l6-6M200.6 17.4l6-6M200.6 20.2l6-6M200.6 23l6-6M200.6 25.8l6-6" stroke-width="1"/></g>'
            '<rect class="o" x="202.9" y="24.4" width="1.4" height="1.4"/><rect class="f" x="202.9" y="26.8" width="1.4" height="1.4"/><rect class="f2" x="202.9" y="29.2" width="1.4" height="1.4"/>'
            '<line class="t" x1="204.4" y1="74" x2="204.4" y2="130" stroke-width="2" stroke-dasharray=".35 1.65"/><line class="t2" x1="203.6" y1="74" x2="203.6" y2="130" stroke-width="3.6" stroke-dasharray=".35 9.65"/>'
            '<path class="t2" d="M202 147.6h3.2M203.6 146v3.2M4.8 201.6h3.2M6.4 200v3.2" stroke-width=".4" stroke-linecap="round"/>'
            '<circle class="t2" cx="203.6" cy="160" r="1.85" stroke-width=".3"/><path class="t2" d="M201.75 160h3.7M203.6 158.15v3.7" stroke-width=".25"/>'
            '<path class="t" d="M203.1 172V260M204.1 172V260" stroke-width=".2"/>'
            '<line class="t2" x1="203.6" y1="269" x2="203.6" y2="285" stroke-width="3.6" stroke-dasharray=".3 .6 .7 .5 .2 .9"/>'
            '<line class="t ry" x1="12" y1="13.7" x2="198" y2="13.7" stroke-width="1.2" stroke-dasharray=".3 4.7"/>'
            f'<line class="t" x1="155.6" y1="294.3" x2="182" y2="294.3" stroke-width="1.2" stroke-dasharray="1.6 .8"/><rect class="o" x="{155.6 + (n - 1) * 2.4:.1f}" y="293.7" width="1.6" height="1.2"/></svg>')
def fx(n):
    i = lambda cs: ''.join(f'<i class="{c}"></i>' for c in cs.split())
    return '<div class="fx" aria-hidden="true">' + i('lz a1 a2') + SV1 + i('c1 c2 c3 c4 pt tp bs n1 ra n2 gl1 gl2 gl3') + sv2(n) + '</div>'

def aplica(html):
    if os.environ.get('GUIA_DISENO') == '1': return html
    n = [0]
    def pon(m): n[0] += 1; return m.group(1) + fx(n[0])
    html = re.sub(r'(<div class="pag[^"]*">)', pon, html); assert n[0] == TOTAL, n
    return html.replace('</style></head>', open(AQUI + '/futuro.css', encoding='utf-8').read() + '</style></head>', 1)

# Catalogo: (donde, selector dentro de la pagina, mejora). Donde: T todas, C las de contenido y referencias, P portada, Z cierre.
T = [(x, '') for x in ('Rejilla técnica que se desvanece', 'Luz suave arriba a la izquierda', 'Luz de color arriba a la derecha', 'Luz dorada abajo a la izquierda', 'Órbita de trazos', 'Órbita fina concéntrica', 'Satélite de oro en la órbita',
     'Arco de trazos abajo a la izquierda', 'Arco fino concéntrico', 'Esquinas marcadas en diagonal', 'Esquineras de visor en las cuatro esquinas', 'Puntos de anclaje en las esquinas de la caja', 'Filo de luz en el borde superior', 'Filo de luz en el borde inferior',
     'Marcas de regla en el borde superior', 'Marcas de regla en el borde inferior', 'Matriz de puntos en el margen izquierdo', 'Nodo en anillo al inicio del carril', 'Carril vertical en el margen izquierdo', 'Rombo a mitad del carril', 'Cruces de registro en los márgenes',
     'Tres galones en el margen izquierdo', 'Mira con punto de oro', 'Pestaña de rayas diagonales', 'Tres cuadraditos de estado', 'Regla de marcas en el margen derecho', 'Retícula en el margen derecho', 'Doble línea vertical en el margen derecho', 'Código de barras decorativo', 'Indicador de página de once bloques, con el actual en oro')]
T += [(x, '.pie') for x in ('Línea del pie en degradado', 'Tramo de oro al inicio del pie', 'Número de página en píldora con aro', 'Lobo del pie en color')]
T += [(x, '.frase') for x in ('Frase final con borde en degradado', 'Esquinera en la frase final', 'Sombra dura en la frase final', 'Barras de señal en la frase final', 'Línea de luz tras «En una frase»')]
C = [('Barra de progreso con marcas de regla', '.raya'), ('Relleno de la barra de morado a oro', '.raya i'), ('Nodo de oro con halo en la punta de la barra', '.raya i'), ('Línea de luz tras la etiqueta de sección', '.cab .et'), ('Número de sección en píldora con degradado y aro', '.cab .et b'),
     ('Trazo de luz bajo el titular', '.cab h1'), ('Rombo de oro del titular sobre el carril', '.cab h1'), ('Nodo en anillo de la entradilla sobre el carril', '.cab .sub'), ('Número gigante de fondo en trazo hueco', '.cab .fant'), ('Línea de escáner bajo la cabecera', '.cab'), ('Rombo al inicio de la línea de escáner', '.cab'),
     ('Filo de luz en el borde superior de las tarjetas', '.tj'), ('Esquinera en las tarjetas', '.tj'), ('Sombra dura desplazada en las tarjetas', '.tj'), ('Borde de las tarjetas en lila técnico', '.tj'), ('Rombo delante de los títulos de tarjeta', '.tj h3'), ('Línea de luz tras las etiquetas', '.ante'),
     ('Velo de color junto al filete de las tarjetas con borde', '.tj.borde'), ('Tarjetas oscuras con degradado y luz en la esquina', '.tj.noche'), ('Sombra dura morada y borde índigo en las tarjetas oscuras', '.tj.noche'), ('Filo y esquinera de oro en las tarjetas oscuras', '.tj.noche'), ('Aro fino en las tarjetas suaves', '.tj.suave, .tj.caso'),
     ('Línea de luz entre la cifra y el texto', '.dato'), ('Trazo de oro bajo la cifra', '.dato .cifra'), ('Números de los pasos con degradado y aro', 'ol.pasos'), ('Línea de trazos que une los pasos', 'ol.pasos'), ('Casillas con sombra dura', '.cb'), ('Caja de marcar con degradado y aro', '.marca-c'),
     ('Filo lateral de morado a oro en la caja de marcar', '.marca-c'), ('Viñetas en rombo con aro', 'ul.letra'), ('Cabeceras de tabla con degradado', 'th'), ('Filo de neón bajo las cabeceras de tabla', 'th'), ('Filas alternas con velo', 'table'), ('Líneas de tabla en lila técnico', 'table'), ('Filo vertical en la primera columna', 'table'),
     ('Píldoras con degradado y aro', '.pill'), ('Huecos para escribir con topes de medida en violeta', '.hueco'), ('Números con degradado y aro', '.num, .mapa b.k, .sint div i'), ('Números de aviso con aro', '.lista-n'), ('Cajas con filo lateral morado', '.cuatro, .pide, .apunta, .sint'), ('Cajas de sí y no con filo lateral', '.sino, .haz'),
     ('Cajas de aviso con filo rojo y sombra dura', '.rojo-l'), ('Ilustraciones con aro y sombra dura', 'img.ilu, .mini img, img.th'), ('Etiquetas con aro interior', '.chip'), ('Filo de luz en la caja de referencias', '.refs'), ('Esquinera en la caja de referencias', '.refs'), ('Sombra dura y borde lila en la caja de referencias', '.refs'),
     ('Separadores de trazos entre referencias', '.ref'), ('Velo alterno en las referencias', '.ref'), ('Números de referencia con degradado y aro', '.ref>span'), ('Enlaces DOI con subrayado de luz', '.ref a')]
P = [('Línea de escáner bajo la marca', '.arr'), ('Rombo de oro al inicio de la línea', '.arr'), ('Lobo de la portada en oro', '.mar'), ('Sello «Guía gratuita» en oro con aro', '.gratis'), ('Línea de trazos que une las fichas', '.fichas'), ('Fichas con degradado', '.ficha'), ('Filo de oro en las fichas', '.ficha'),
     ('Esquinera en las fichas', '.ficha'), ('Sombra dura en las fichas', '.ficha'), ('Casillas de las fichas con halo', '.ficha .cb'), ('Ficha destacada con aro de oro', '.ficha.q5'), ('Miniaturas de las fichas con aro', '.ficha img'), ('Etiqueta en oro con línea de luz', '.ante'), ('Trazo de luz bajo el título', 'h1'),
     ('Rombo de oro del título sobre el carril', 'h1'), ('Filete de oro junto a la entradilla', '.sub'), ('Índice con borde claro y sombra dura', '.indice'), ('Luz en diagonal en el índice', '.indice'), ('Filo y esquinera de oro en el índice', '.indice'), ('Rótulo del índice en oro', '.indice p'),
     ('Separadores de trazos en el índice', '.indice li'), ('Números del índice en oro', '.indice li b'), ('Páginas del índice en píldora', '.indice li i'), ('Filete junto a la firma', '.meta')]
Z = [('Aro grande en oro', ''), ('Segundo aro, de trazos', ''), ('Comillas en oro', '.com'), ('Línea de oro junto a las comillas', '.com'), ('Ilustración con aro blanco y sombra dura', 'img.ilu'), ('Nodos de las frases sobre el carril', 'h2'), ('Rombo de oro en la frase clave', 'h2.oro'), ('Trazo de oro bajo la frase clave', 'h2.oro'),
     ('Línea de luz tras «Esta semana»', '.ante'), ('Lista con aro claro y sombra dura', '.lista'), ('Luz en diagonal en la lista', '.lista'), ('Filo de oro en la lista', '.lista'), ('Esquinera de oro en la lista', '.lista'), ('Separadores de trazos en la lista', '.lista div'), ('Casillas redondas con halo, vacías para marcar', '.lista i'),
     ('Filete de oro junto a la firma', '.sig'), ('Enlace con subrayado de oro', '.sig a')]

async def cuenta(ruta):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(); await pg.goto('file://' + os.path.abspath(ruta))
        r = await pg.evaluate('''([T, C, P, Z]) => [...document.querySelectorAll('.pag')].map(p => { const tipo = p.classList.contains('portada') ? 'P' : p.classList.contains('cierre') ? 'Z' : 'C'; const prop = tipo === 'P' ? P : tipo === 'Z' ? Z : C;
            const vale = ([t, s]) => !s || p.querySelector(s); const fx = p.querySelector('.fx') ? 1 : 0; return [tipo, fx ? T.filter(vale).length : 0, fx ? prop.filter(vale).map(x => x[0]) : []]; })''', [T, C, P, Z])
        await b.close(); return r

def texto(pdf):
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
    return [re.sub(r'\s+', ' ', subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), pdf, '-'], capture_output=True, text=True).stdout).strip() for i in range(1, n + 1)]

if __name__ == '__main__':
    if sys.argv[1] == 'cuenta':
        r = asyncio.run(cuenta(sys.argv[2])); tot = [a + len(b) for _, a, b in r]
        print(' '.join(f'p{i + 1}:{t}' for i, t in enumerate(tot)), '· mínimo', min(tot))
        if len(sys.argv) > 3:
            for i, (tipo, a, b) in enumerate(r): print(f'  pág. {i + 1} ({tipo}): {a} comunes + {len(b)} propias: ' + '; '.join(b))
    else:
        a, d = texto(sys.argv[2]), texto(sys.argv[3]); dif = [i + 1 for i, (x, y) in enumerate(zip(a, d)) if x != y]
        print(os.path.basename(sys.argv[3]), f'{len(a)} y {len(d)} páginas ·', 'MISMO TEXTO' if len(a) == len(d) and not dif else f'CAMBIA en las páginas {dif}', f'· {sum(len(x.split()) for x in d)} palabras')
        sys.exit(0 if len(a) == len(d) and not dif else 1)
