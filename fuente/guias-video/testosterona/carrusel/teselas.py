#!/usr/bin/env python3
"""Recorta el objeto de la imagen de cada diapositiva del carrusel del 31/1 y lo deja con los bordes fundidos (WebP con transparencia).
Así la diapositiva pone el color de fondo y el objeto se coloca al tamaño que haga falta sin que se vea el corte.
python3 -I teselas.py <carpeta con los PNG originales>"""
import json, os, sys
import numpy as np
from PIL import Image, ImageFilter
AQUI = os.path.dirname(os.path.abspath(__file__)); ORIG = sys.argv[1].rstrip('/') + '/'
CUAL = {'01': 'portada-testosterona', '02': 'deposito-goteo', '03': 'entrenar-cero', '04': 'seis-de-diez', '05': 'raiz', '06': 'peso-baja-sube', '07': 'dormir-poco', '08': 'dos-analiticas', '09': 'dos-de-cien', '10': 'cierre-testosterona'}
datos = {}
for n, nombre in CUAL.items():
    im = Image.open(ORIG + nombre + '.png').convert('RGB'); a = np.asarray(im).astype(np.int16); H, W = a.shape[:2]
    bg = np.median(np.concatenate([a[:60].reshape(-1, 3), a[:, :60].reshape(-1, 3), a[:, -60:].reshape(-1, 3)]), axis=0)
    m = np.abs(a - bg).max(axis=2) > 14
    ys = np.where(m.sum(axis=1) > 8)[0]; xs = np.where(m.sum(axis=0) > 8)[0]
    x0, x1, y0, y1 = max(0, xs.min() - 56), min(W, xs.max() + 56), max(0, ys.min() - 50), min(H, ys.max() + 64)
    rec = im.crop((x0, y0, x1, y1)); w, h = rec.size; F = 46
    r = np.asarray(rec).astype(np.int16); hh = int(h * 0.6); borde = np.concatenate([r[:24].reshape(-1, 3), r[:hh, :24].reshape(-1, 3), r[:hh, -24:].reshape(-1, 3)]); bg = np.median(borde, axis=0)
    ax = np.minimum(np.arange(w), np.arange(w)[::-1]).clip(0, F) / F; ay = np.minimum(np.arange(h), np.arange(h)[::-1]).clip(0, F) / F
    alfa = (np.outer(ay, ax) ** 0.5).clip(0, 1); alfa = alfa * alfa * (3 - 2 * alfa)
    # mate: lejos del objeto el fondo de la imagen se vuelve transparente del todo, para que no quede ni rastro del recorte
    dist = np.abs(r - bg).max(axis=2); cerca = Image.fromarray(((dist > 9) * 255).astype(np.uint8), 'L').resize((w // 4, h // 4), Image.BILINEAR)
    cerca = cerca.filter(ImageFilter.MaxFilter(27)).filter(ImageFilter.GaussianBlur(9)).resize((w, h), Image.BICUBIC)
    mate = np.asarray(cerca).astype(np.float32) / 255; mate = (mate * 1.35).clip(0, 1); mate = mate * mate * (3 - 2 * mate)
    alfa = (alfa * mate * 255).astype(np.uint8)
    rec.putalpha(Image.fromarray(alfa, 'L')); sal = f'{AQUI}/teselas/car-{n}.webp'; rec.save(sal, 'WEBP', quality=90, method=6)
    datos[n] = {'imagen': nombre, 'fondo': '#%02X%02X%02X' % tuple(int(round(v)) for v in bg), 'w': w, 'h': h, 'kb': os.path.getsize(sal) // 1024}
    print(n, datos[n])
json.dump(datos, open(AQUI + '/teselas/datos.json', 'w'), indent=1)
