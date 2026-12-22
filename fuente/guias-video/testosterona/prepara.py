#!/usr/bin/env python3
"""Deja en img/ las imágenes de la guía del 31/1 recortadas alrededor del objeto (para que no salga pequeño):
cuadradas las de las fichas pequeñas (mini) y 3:2 las que van al lado de un texto.
python3 -I prepara.py <carpeta con los PNG originales>"""
import os, sys
import numpy as np
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); O = sys.argv[1].rstrip('/') + '/'
MINI = ['ico-goteo', 'ico-gimnasio', 'ico-bote', 'ico-analitica', 'vitamina-d', 'raiz', 'paquete', 'dos-de-cien', 'hoja-analitica']
ILU = ['deposito-goteo', 'entrenar-cero', 'para-que-entreno', 'cincuenta-botes', 'siete-de-nueve', 'foto-de-un-momento', 'peso-baja-sube', 'dormir-poco', 'peso-sueno-fuerza', 'tres-sintomas', 'dos-analiticas', 'gel-receta']
ENTERA = ['cierre-testosterona']

def recorte(nombre, rel, llena):
    """rel = ancho/alto del recorte; llena = parte del recorte que ocupa el objeto en su lado más justo."""
    im = Image.open(O + nombre + '.png').convert('RGB'); a = np.asarray(im).astype(np.int16); H, W = a.shape[:2]
    bg = np.median(np.concatenate([a[:40].reshape(-1, 3), a[:, :40].reshape(-1, 3), a[:, -40:].reshape(-1, 3)]), axis=0)
    m = np.abs(a - bg).max(axis=2) > 16
    ys = np.where(m.sum(axis=1) > 6)[0]; xs = np.where(m.sum(axis=0) > 6)[0]
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + (y1 - y0) * 0.02
    w = max((x1 - x0) / llena, (y1 - y0) / llena * rel); h = w / rel
    w = min(w, max(W, H * rel)); h = w / rel
    caja = [int(round(cx - w / 2)), int(round(cy - h / 2)), int(round(cx + w / 2)), int(round(cy + h / 2))]
    lienzo = Image.new('RGB', (caja[2] - caja[0], caja[3] - caja[1]), tuple(int(round(v)) for v in bg))
    ox, oy = max(0, caja[0]), max(0, caja[1]); trozo = im.crop((ox, oy, min(W, caja[2]), min(H, caja[3])))
    lienzo.paste(trozo, (ox - caja[0], oy - caja[1])); return lienzo

for n in MINI: recorte(n, 1, 0.80).resize((500, 500), Image.LANCZOS).save(f'{AQUI}/img/{n}.jpg', quality=88)
for n in ILU: recorte(n, 1.5, 0.84).resize((900, 600), Image.LANCZOS).save(f'{AQUI}/img/{n}.jpg', quality=88)
for n in ENTERA: Image.open(O + n + '.png').convert('RGB').resize((900, 900), Image.LANCZOS).save(f'{AQUI}/img/{n}.jpg', quality=88)
print(sorted(os.listdir(AQUI + '/img')))
