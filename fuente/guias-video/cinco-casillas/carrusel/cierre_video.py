#!/usr/bin/env python3
"""La última diapositiva de cada carrusel anuncia el vídeo (domingo, 17:00). Recorta el objeto de cierre de cada vídeo
(mismo recorte con bordes fundidos que teselas.py) y cambia el bloque S['10-guia'] de cada genera.py.
python3 -I cierre_video.py teselas | bloque"""
import json, os, re, sys
import numpy as np
from PIL import Image, ImageFilter
T = '/home/claude/trabajo/'
C = {'carrusel': dict(orig=T + 'img-orig/cierre.png', t1='Si a los 50 puedes hacer estas 5 cosas,', t2='envejeces bien', dia='10', oscuro=False, fondo="FONDO['10']"),
     'carrusel17': dict(orig=T + 'img17/cierre-cinta.png', t1='Por qué te sale barriga a partir', t2='de los 40 y cómo bajarla', dia='17', oscuro=True, fondo="FONDO.get('10', V)"),
     'carrusel24': dict(orig=T + 'img24/cierre-musculo.png', t1='Ganar músculo después de los 50:', t2='lo que nadie te explica', dia='24', oscuro=True, fondo="FONDO.get('10', V)")}

def tesela(ruta, sal):
    im = Image.open(ruta).convert('RGB'); a = np.asarray(im).astype(np.int16); H, W = a.shape[:2]
    bg = np.median(np.concatenate([a[:60].reshape(-1, 3), a[:, :60].reshape(-1, 3), a[:, -60:].reshape(-1, 3)]), axis=0)
    m = np.abs(a - bg).max(axis=2) > 14
    ys = np.where(m.sum(axis=1) > 8)[0]; xs = np.where(m.sum(axis=0) > 8)[0]
    x0, x1, y0, y1 = max(0, xs.min() - 56), min(W, xs.max() + 56), max(0, ys.min() - 50), min(H, ys.max() + 64)
    rec = im.crop((x0, y0, x1, y1)); w, h = rec.size; F = 46
    r = np.asarray(rec).astype(np.int16); hh = int(h * 0.6); borde = np.concatenate([r[:24].reshape(-1, 3), r[:hh, :24].reshape(-1, 3), r[:hh, -24:].reshape(-1, 3)]); bg = np.median(borde, axis=0)
    ax = np.minimum(np.arange(w), np.arange(w)[::-1]).clip(0, F) / F; ay = np.minimum(np.arange(h), np.arange(h)[::-1]).clip(0, F) / F
    alfa = (np.outer(ay, ax) ** 0.5).clip(0, 1); alfa = alfa * alfa * (3 - 2 * alfa)
    dist = np.abs(r - bg).max(axis=2); cerca = Image.fromarray(((dist > 9) * 255).astype(np.uint8), 'L').resize((w // 4, h // 4), Image.BILINEAR)
    cerca = cerca.filter(ImageFilter.MaxFilter(27)).filter(ImageFilter.GaussianBlur(9)).resize((w, h), Image.BICUBIC)
    mate = np.asarray(cerca).astype(np.float32) / 255; mate = (mate * 1.35).clip(0, 1); mate = mate * mate * (3 - 2 * mate)
    rec.putalpha(Image.fromarray((alfa * mate * 255).astype(np.uint8), 'L')); rec.save(sal, 'WEBP', quality=90, method=6)
    return {'imagen': os.path.basename(ruta)[:-4], 'fondo': '#%02X%02X%02X' % tuple(int(round(v)) for v in bg), 'w': w, 'h': h, 'kb': os.path.getsize(sal) // 1024}

def bloque(c):
    d = C[c]; obj = "objeto('10', 6, -10, oscuro=True)" if d['oscuro'] else "objeto('10', 6, -10)"
    return f'''S['10-guia'] = ('El vídeo completo, el domingo a las 17:00 en YouTube', f"""<div style="{{RAIZ({d['fondo']}, '#FFFFFF')}}">
{{ANILLO}}
{{cabecera(10, True)}}
<div style="margin-top: 44px; align-self: flex-start; font-size: 24px; font-weight: 800; letter-spacing: 0.14em; color: {{V2}}; background: {{LILA}}; border-radius: 999px; padding: 10px 24px; position: relative">NUEVO VÍDEO · YOUTUBE</div>
<h1 style="margin: 26px 0 0; font-size: 88px; line-height: 1.0; font-weight: 900; letter-spacing: -0.03em; position: relative">El domingo<br>a las 17:00,<br>el vídeo completo</h1>
<p style="margin: 26px 0 0; font-size: 34px; line-height: 1.3; font-weight: 500; color: #F1E8FC; position: relative">«{d['t1']}<br>{d['t2']}».<br>Domingo {d['dia']} de enero, en YouTube.</p>
{{{obj}}}
<div style="background: #FFFFFF; color: {{TINTA}}; border-radius: 36px; padding: 30px 34px 28px; display: flex; flex-direction: column; box-shadow: 10px 12px 0 {{V2}}; position: relative">
<div style="display: flex; align-items: center; gap: 24px"><div aria-hidden="true" style="flex: none; width: 68px; height: 68px; border-radius: 18px; background: {{V}}; display: flex; align-items: center; justify-content: center"><svg width="40" height="40" viewBox="0 0 24 24" fill="#FFFFFF"><path d="M8 5.5v13a1 1 0 0 0 1.53.85l10.4-6.5a1 1 0 0 0 0-1.7L9.53 4.65A1 1 0 0 0 8 5.5z"/></svg></div>
<div style="display: flex; flex-direction: column; gap: 6px"><div style="font-size: 21px; font-weight: 800; letter-spacing: 0.14em; color: {{V}}">PARA VERLO</div><div style="font-size: 50px; line-height: 1.08; font-weight: 800; letter-spacing: -0.015em">El enlace está en mi perfil.</div></div>
</div>
<p style="margin: 16px 0 0; font-size: 28px; line-height: 1.32; font-weight: 500; color: #3A3550">La guía gratuita está en la descripción del vídeo.</p>
</div>
<div style="display: flex; align-items: center; justify-content: space-between; margin-top: 30px; font-size: 26px; font-weight: 700; color: {{LILA}}; position: relative"><span>#FuerzaBasadaEnEvidencia</span><span>YouTube · @FuerzaBasadaEnEvidencia</span></div>
</div>""")

'''

if sys.argv[1] == 'teselas':
    for c, d in C.items():
        p = T + c + '/teselas/datos.json'; datos = json.load(open(p)); datos['10'] = tesela(d['orig'], T + c + '/teselas/car-10.webp'); json.dump(datos, open(p, 'w'), indent=1); print(c, datos['10'])
else:
    for c in C:
        p = T + c + '/genera.py'; s = open(p, encoding='utf-8').read(); i = s.index("S['10-guia'] = ("); j = s.index('def escribe():')
        open(p, 'w', encoding='utf-8').write(s[:i] + bloque(c) + s[j:]); print(c, 'bloque cambiado')
