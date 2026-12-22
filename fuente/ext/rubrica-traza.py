# Limpia y traza las rubricas que mando Pelayo (22/12/2026): PNG transparentes en cuatro colores y SVG de un solo trazo.
# Uso: python3 traza.py  (lee orig/*.png, escribe kit/ y web/)
import numpy as np, potrace, os
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__))
COLORES = {'tinta': (20, 11, 58), 'morado': (89, 62, 222), 'oro': (240, 198, 116), 'blanco': (255, 255, 255)}
os.makedirs(f'{AQUI}/kit', exist_ok=True); os.makedirs(f'{AQUI}/web', exist_ok=True)

def camino(bm, escala, dec):
    """Traza un mapa de bits y devuelve el atributo d de un <path> (relleno par-impar)."""
    # potracer invierte lo que recibe (espera una imagen: claro = papel), asi que se le pasa el papel
    plist = potrace.Bitmap(~bm).trace(turdsize=12, alphamax=1.0, opticurve=True, opttolerance=0.5)
    f = (lambda v: str(int(round(v * escala)))) if dec == 0 else (lambda v: f'{v * escala:.{dec}f}'.rstrip('0').rstrip('.'))
    p = lambda pt: f'{f(pt.x)} {f(pt.y)}'
    out = []
    for c in plist:
        out.append('M' + p(c.start_point))
        for s in c.segments:
            if s.is_corner: out.append('L' + p(s.c) + 'L' + p(s.end_point))
            else: out.append('C' + p(s.c1) + ' ' + p(s.c2) + ' ' + p(s.end_point))
        out.append('Z')
    return ''.join(out), len(plist)

for nombre in ('pelayo', 'pelayo-f-cidon', 'pfc'):
    g = np.asarray(Image.open(f'{AQUI}/orig/{nombre}.png').convert('L')).astype(np.float32)
    # tinta = oscuro. Niveles: por encima de 215 es papel; por debajo de 70, tinta plena
    alfa = np.clip((215 - g) / (215 - 70), 0, 1)
    ys, xs = np.where(alfa > .5); m = 24
    y0, y1, x0, x1 = max(0, ys.min() - m), min(g.shape[0], ys.max() + m + 1), max(0, xs.min() - m), min(g.shape[1], xs.max() + m + 1)
    alfa = alfa[y0:y1, x0:x1]; h, w = alfa.shape
    # PNG transparentes (conservan el suavizado del original)
    for c, rgb in COLORES.items():
        im = np.zeros((h, w, 4), np.uint8); im[..., 0], im[..., 1], im[..., 2] = rgb; im[..., 3] = (alfa * 255).astype(np.uint8)
        Image.fromarray(im, 'RGBA').save(f'{AQUI}/kit/rubrica-{nombre}-{c}.png')
    bm = alfa > .5
    d_full, n = camino(bm, 1, 1)
    open(f'{AQUI}/kit/rubrica-{nombre}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><path fill="#140B3A" fill-rule="evenodd" d="{d_full}"/></svg>\n')
    # para la web: caja de 1000 de ancho y coordenadas enteras (pesa poco), color = currentColor
    e = 1000 / w; d_web, _ = camino(bm, e, 0); H = int(round(h * e))
    open(f'{AQUI}/web/rubrica-{nombre}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {H}"><path fill="currentColor" fill-rule="evenodd" d="{d_web}"/></svg>\n')
    print(nombre, 'recorte', (w, h), 'trazos', n, 'svg completo', len(d_full), 'bytes; web', len(d_web), 'bytes; alto web', H)
