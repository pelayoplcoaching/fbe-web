"""Arreglo para el modo oscuro de la app de Gmail (iPhone y Android).

Gmail, con el movil en modo oscuro, invierte los colores lisos (fondos y
letras) pero NO los degradados (background-image). Donde hay letra encima de
un degradado, la letra cambia y el fondo no, y deja de leerse (14/12/2026,
boletin del 13/12 visto por Pelayo en la app de Gmail).

Este guion quita el degradado de todo elemento que tenga texto dentro y deja
su color liso de respaldo (que ya estaba en `background:#...`). Asi Gmail
invierte fondo y letra a la vez y se sigue leyendo. Los degradados sin texto
(franjas, separadores) se quedan.

Uso: python3 gmail.py entrada.html salida.html  (salida puede ser la misma)
"""
import re, sys
from html.parser import HTMLParser

VACIOS = {'br', 'img', 'meta', 'link', 'hr', 'input', 'col', 'source', 'wbr'}

class Arbol(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=False)
        s.pila, s.elems = [], []
    def handle_starttag(s, tag, attrs):
        pos = s.getpos()
        st = dict(attrs).get('style') or ''
        e = {'tag': tag, 'pos': pos, 'grad': 'gradient' in st, 'texto': False}
        s.elems.append(e)
        if tag not in VACIOS:
            s.pila.append(e)
    def handle_endtag(s, tag):
        for i in range(len(s.pila) - 1, -1, -1):
            if s.pila[i]['tag'] == tag:
                del s.pila[i:]
                break
    def _txt(s, d):
        if re.sub(r'(&nbsp;|&#160;|\s|\xa0|&zwnj;|&#847;)', '', d):
            for e in s.pila:
                e['texto'] = True
    handle_data = _txt
    def handle_entityref(s, n):
        if n not in ('nbsp', 'zwnj'):
            s._txt('x')
    def handle_charref(s, n):
        if n not in ('160', '847'):
            s._txt('x')

def arregla(t):
    a = Arbol(); a.feed(t)
    lineas = t.split('\n')
    inicio = [0]
    for l in lineas:
        inicio.append(inicio[-1] + len(l) + 1)
    quitar = [e for e in a.elems if e['grad'] and e['texto']]
    # de atras adelante para no mover posiciones
    for e in sorted(quitar, key=lambda e: e['pos'], reverse=True):
        p = inicio[e['pos'][0] - 1] + e['pos'][1]
        fin = t.index('>', p)
        etq = t[p:fin]
        nueva = re.sub(r'background-image:[^;"]*(\([^"]*?\)\s*)*;?', '', etq)
        # por si quedo algun resto de degradado con varias capas
        nueva = re.sub(r'background-image:[^"]*?gradient\([^"]*?\)(?=;|")', '', nueva)
        t = t[:p] + nueva + t[fin:]
    return t, len(quitar)

if __name__ == '__main__':
    t = open(sys.argv[1]).read()
    t, n = arregla(t)
    open(sys.argv[2], 'w').write(t)
    resto = t.count('gradient')
    print(f'Degradados quitados (con texto encima): {n}; degradados que quedan (sin texto): {resto}')
