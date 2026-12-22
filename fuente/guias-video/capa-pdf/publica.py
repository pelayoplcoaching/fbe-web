#!/usr/bin/env python3
"""Pinta la capa «futuro» sobre las dos guías que no tienen generador (27/12/2026 y 3/1/2027) y deja al día lo que sale de ellas:
el PDF publicado, las hojas que enseña su landing, la portada de «Guías gratis» y la portada del boletín.

python3 fuente/guias-video/capa-pdf/publica.py                    las dos
python3 fuente/guias-video/capa-pdf/publica.py mes-a-mes          solo una (mes-a-mes | primeras-semanas)

Parte siempre de `original/` (el PDF de ReportLab tal como se publicó el 19/11/2026): pintar dos veces sobre el mismo PDF no vale.
Para volver a la guía de antes basta copiar el de `original/` a su carpeta y volver a sacar las miniaturas de él."""
import os, subprocess, sys, tempfile
sys.dont_write_bytecode = True
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(AQUI, '..', '..', '..')) + '/'
sys.path.insert(0, AQUI)
import futuro_pdf as F

GUIAS = {  # hojas: (página del PDF, nombre en <carpeta>/img/); correo: fecha del boletín que enseña la portada
    'mes-a-mes': dict(carpeta='guia-mes-a-mes', pdf='guia-un-ano-de-fuerza-mes-a-mes.pdf', correo='2026-12-27', hojas=((1, 'portada-guia'), (2, 'calendario-guia'))),
    'primeras-semanas': dict(carpeta='guia-primeras-semanas', pdf='guia-las-primeras-4-semanas.pdf', correo='2027-01-03', hojas=((1, 'portada-guia'), (6, 'hoja-sesiones'))),
}


def miniaturas(k, pdf=None):
    g = GUIAS[k]; pdf = pdf or R + g['carpeta'] + '/' + g['pdf']
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['pdftoppm', '-r', '110', '-png', pdf, t + '/p'], check=True)
        pag = lambda n: Image.open(f'{t}/p-{n:02d}.png').convert('RGB')
        for n, nombre in g['hojas']:
            pag(n).resize((640, 905), Image.LANCZOS).save(f'{R}{g["carpeta"]}/img/{nombre}.webp', quality=82, method=6)
        pag(1).resize((640, 906), Image.LANCZOS).save(f'{R}fuente/guias-pdf/portadas/{g["carpeta"]}.webp', quality=82, method=6)
        pag(1).resize((240, 339), Image.LANCZOS).save(f'{R}correo/boletin/{g["correo"]}-guia.jpg', quality=86, optimize=True)
    print('  miniaturas:', ', '.join(f'img/{n}.webp' for _, n in g['hojas']), '· portada de Guías gratis · portada del boletín')


def una(k):
    g = GUIAS[k]; antes = f'{AQUI}/original/{g["pdf"]}'; sal = R + g['carpeta'] + '/' + g['pdf']
    F.aplica(antes, sal, False)
    r = subprocess.run([sys.executable, AQUI + '/futuro_pdf.py', 'texto', antes, sal])
    assert r.returncode == 0, 'la capa ha cambiado el texto o los enlaces: no se publica'
    miniaturas(k)


if __name__ == '__main__':
    for k in (sys.argv[1:] or GUIAS):
        una(k)
