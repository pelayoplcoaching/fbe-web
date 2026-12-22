#!/usr/bin/env python3
"""Imagenes del diseno 2 de los boletines de enero de 2027 (22/12/2026): deja en correo/boletin/ las miniaturas
de arcilla de cada boletin, recortadas alrededor del objeto. Las originales (PNG de Pelayo) estan en la carpeta de trabajo.
  python3 -I imagenes2.py <carpeta de trabajo con img-orig, img17, img24, img31> <raiz del repositorio>
Nombres: <fecha>-p1..p5 (los cinco puntos), -analogia, -c1..c3 (las tres claves), -tarea, -cierre, -video, y fonendo.jpg (comun)."""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recorta import recorte
TR, REPO = sys.argv[1].rstrip('/') + '/', sys.argv[2].rstrip('/') + '/'
SAL = REPO + 'correo/boletin/'
MAPA = {
 '2027-01-10': dict(d='img-orig', p=['casilla-1-pierna', 'casilla-2-silla', 'casilla-3-suelo', 'casilla-4-paso', 'casilla-5-mano'], analogia='itv', c=['cuatro-en-casa', 'escena-mano', 'car-08-plan'], tarea='doce-semanas', cierre='cierre', video='art-cinco-casillas'),
 '2027-01-17': dict(d='img17', p=['ico-bascula', 'pantalon', 'dos-grasas', 'cinta-maniqui', 'mitad-altura'], analogia='cajon', c=['ico-cinta', 'fuerza-y-aerobico', 'ico-comida'], tarea='cuatro-semanas', cierre='cierre-cinta', video='art-barriga'),
 '2027-01-24': dict(d='img24', p=['un-kilo', 'cerca-del-fallo', 'silla-escaleras', 'cuatro-anos', 'la-mitad'], analogia='sarten', c=['ico-esfuerzo', 'ico-peso', 'ico-progresar'], tarea='ico-ultima-serie', cierre='cierre-musculo', video='art-musculo-50'),
 '2027-01-31': dict(d='img31', p=['grifo-abierto', 'entrenar-cero', 'seis-de-diez', 'peso-baja-sube', 'dormir-poco'], analogia='deposito-goteo', c=['ico-peso', 'ico-sueno', 'ico-analitica'], tarea=None, cierre='cierre-testosterona', video='art-testosterona'),
}
def cuadro(ruta, lado, llena=0.80, q=82): return recorte(ruta, 1, llena)[0].resize((lado, lado), Image.LANCZOS)
tot = 0
for f, M in MAPA.items():
    o = TR + M['d'] + '/'; hechos = []
    def guarda(im, n, q=82):
        global tot
        p = f'{SAL}{f}-{n}.jpg'; im.save(p, quality=q, optimize=False, progressive=True); tot += os.path.getsize(p); hechos.append(f'{n} {os.path.getsize(p) // 1024}k')
    for i, n in enumerate(M['p'], 1): guarda(cuadro(o + n + '.png', 168), f'p{i}')
    guarda(cuadro(o + M['analogia'] + '.png', 200), 'analogia')
    for i, n in enumerate(M['c'], 1): guarda(cuadro(o + n + '.png', 112, 0.84), f'c{i}')
    if M['tarea']: guarda(cuadro(o + M['tarea'] + '.png', 160), 'tarea')
    guarda(cuadro(o + M['cierre'] + '.png', 208, 0.74), 'cierre')
    v = Image.open(o + M['video'] + '.png').convert('RGB'); W, H = v.size; h = W // 2; y = int((H - h) * 0.55)
    guarda(v.crop((0, y, W, y + h)).resize((1056, 528), Image.LANCZOS), 'video', 76)
    print(f, ' · '.join(hechos))
m = cuadro(TR + 'img-orig/medico.png', 112, 0.84); m.save(SAL + 'fonendo.jpg', quality=82); print('fonendo', os.path.getsize(SAL + 'fonendo.jpg') // 1024, 'k · total', tot // 1024, 'k')
