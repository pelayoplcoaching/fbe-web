# publica.py [id ...]: deja en pdf/ (raíz de la web) los PDF de /tmp/guias, más ligeros, con la portada y dos páginas de muestra en webp.
# Uso: python3 lee.py ... ; python3 correcciones.py ; python3 pinta.py todas /tmp/guias ; python3 publica.py
import json, os, sys, io
import pymupdf
from PIL import Image
AQ = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.join(AQ, '..', '..', 'pdf'); os.makedirs(RAIZ, exist_ok=True)
G = json.load(open(os.path.join(AQ, 'guias.json'), encoding='utf-8')); pag = {}
fich = os.path.join(AQ, 'paginas.json')
if os.path.exists(fich): pag = json.load(open(fich, encoding='utf-8'))
for i in (sys.argv[1:] or [k for k in G if k[0] != '_']):
    a = G[i]['archivo']; d = pymupdf.open(f'/tmp/guias/{a}.pdf')
    d.set_metadata({**d.metadata, 'title': G[i].get('titulo') or G[i]['corto'], 'author': 'Pelayo Fernández Cidón', 'subject': 'Guía gratuita de Fuerza Basada en Evidencia', 'creator': 'fuerzabasadaenevidencia.com', 'producer': ''})
    d.save(f'{RAIZ}/{a}.pdf', garbage=4, deflate=True, use_objstms=1)
    # muestras: la portada y las dos páginas interiores con más tabla o caja (más texto), nunca la última
    n = len(d); muestra = sorted(sorted(range(2, max(3, n - 3)), key=lambda p: -len(d[p].get_text()))[:2])
    for k, p in enumerate([0] + muestra):
        x = d[p].get_pixmap(matrix=pymupdf.Matrix(1.6, 1.6)); im = Image.frombytes('RGB', (x.width, x.height), x.samples); w = 640
        im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(f'{RAIZ}/{a}-{k}.webp', quality=80 if k else 84, method=6)
    pag[i] = {'n': n, 'kb': round(os.path.getsize(f'{RAIZ}/{a}.pdf') / 1024), 'alto': round(d[0].rect.height * 640 / d[0].rect.width)}
    print(a, pag[i], [p + 1 for p in muestra], [os.path.getsize(f'{RAIZ}/{a}-{k}.webp') // 1024 for k in range(3)])
json.dump(pag, open(fich, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
