#!/usr/bin/env python3
"""Las pegatinas del lobo, de la app a la web (25/12/2026). Se lanza a mano; no lo hace generar.sh.
Uso: python3 fuente/pegatinas/coloca.py <carpeta con web/imagenes/pegatinas y web/src/datos/pegatinas-catalogo.js de fbe-equipo>
Copia las de 512 (las que se llevan: 512 x 512, webp, menos de 100 KB) a pegatinas-lobo/ y las de 256 a pegatinas-lobo/m/, escribe
catalogo.json y dibuja la cabecera (web-img/web-pegatinas.webp). El repositorio de la app solo se lee."""
import glob, json, os, shutil, sys
from PIL import Image, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); RZ = os.path.dirname(os.path.dirname(AQ)); APP = sys.argv[1]
t = open(f'{APP}/web/src/datos/pegatinas-catalogo.js', encoding='utf-8').read()
j = json.loads(t[t.index('/* CATALOGO */') + 14:t.index('/* FIN */')])
# Los veinte grupos de la app, en trece: cada uno cabe en un paquete de WhatsApp (30 como mucho)
G = [('reacciones', 'Reacciones', 'reacciones reacciones2'), ('entreno', 'Entreno', 'entreno ejercicios'), ('cardio', 'Cardio y deporte', 'cardio'), ('humor', 'Humor de gimnasio', 'humor'),
     ('coach', 'Con tu entrenador', 'coach coach2 atleta'), ('constancia', 'Constancia', 'constancia'), ('evidencia', 'Evidencia', 'evidencia evidencia2'), ('celebrar', 'Celebrar', 'celebrar'),
     ('fechas', 'Fechas', 'fechas estaciones'), ('comida', 'Comida', 'comida'), ('descanso', 'Descanso', 'descanso'), ('animo', 'Cómo estoy', 'animo'), ('vida', 'Vida real', 'vida habitos')]
de = {x: g for g, _, l in G for x in l.split()}
os.makedirs(f'{RZ}/pegatinas-lobo/m', exist_ok=True); sal = []
for k, rot, g, emo in j['pegatinas']:
    n = k[1:]
    for lado, dest in (('512', 'pegatinas-lobo'), ('256', 'pegatinas-lobo/m')):
        f, = glob.glob(f'{APP}/web/imagenes/pegatinas/{k}-{lado}.*.webp'); shutil.copyfile(f, f'{RZ}/{dest}/lobo-{n}.webp')
    sal.append([n, rot, de[g], emo])
orden = [g for g, _, _ in G]; sal.sort(key=lambda x: (orden.index(x[2]), x[0]))
json.dump({'grupos': [[g, r] for g, r, _ in G], 'pegatinas': sal}, open(f'{AQ}/catalogo.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
# La cabecera: cuatro pegatinas sueltas, sin fondo (en el movil van debajo del texto, enteras)
W, H = 864, 760; im = Image.new('RGBA', (W, H), (30, 15, 74, 0))
for n, tam, x, y, g in (('071', 320, 60, 24, 7), ('021', 330, 490, -16, -5), ('035', 340, 30, 380, -6), ('001', 400, 420, 326, 4)):
    s = Image.open(f'{RZ}/pegatinas-lobo/lobo-{n}.webp').convert('RGBA').resize((tam, tam), Image.LANCZOS).rotate(g, Image.BICUBIC, expand=True)
    so = Image.new('RGBA', (W, H), (8, 4, 30, 0)); al = Image.new('L', (W, H), 0); al.paste(s.split()[3], (x + 5, y + 14)); so.putalpha(al.filter(ImageFilter.GaussianBlur(11)).point(lambda v: int(v * .5)))
    im = Image.alpha_composite(im, so); capa = Image.new('RGBA', (W, H), (30, 15, 74, 0)); capa.paste(s, (x, y)); im = Image.alpha_composite(im, capa)
im.save(f'{RZ}/fuente/web-img/web-pegatinas.webp', quality=88, method=6)
print(len(sal), 'pegatinas', {g: sum(1 for x in sal if x[2] == g) for g in orden})
