#!/usr/bin/env python3
"""Comprueba que dos versiones de un correo dicen lo mismo: mismo texto a la vista, mismos enlaces y mismas descripciones de imagen.
  python3 fuente/correos/boletines/mismo_texto.py <antes.html> <despues.html>
Un emoji que pasa a ser una imagen con ese emoji de texto alternativo cuenta como el mismo texto. Las imagenes de adorno (alt vacio) no cuentan."""
import html, re, sys
def texto(p):
    s = open(p, encoding='utf-8').read(); s = re.sub(r'<(style|title)[^>]*>.*?</\1>', ' ', s, flags=re.S)
    s = re.sub(r'<div style="display:none[^>]*>(.*?)</div>', r' \1 ', s, flags=re.S)
    s = re.sub(r'<img[^>]*\balt="([^"A-Za-z0-9]{1,4})"[^>]*>', r' \1 ', s)  # emoji hecho imagen
    alts = [html.unescape(x) for x in re.findall(r'<img[^>]*\balt="([^"]+)"', s) if re.search(r'[A-Za-z]', x)]
    hrefs = re.findall(r'<a[^>]*\bhref="([^"]+)"', s)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', s)).replace('\u00a0', ' ').replace('\u034f', '').replace('\u200c', '')
    return re.sub(r'\s+', ' ', t).strip().split(' '), alts, hrefs
a, b = texto(sys.argv[1]), texto(sys.argv[2]); ok = True
if a[0] != b[0]:
    ok = False; i = next((i for i, (x, y) in enumerate(zip(a[0], b[0])) if x != y), min(len(a[0]), len(b[0])))
    print('TEXTO DISTINTO en la palabra', i, '\n  antes:  ', ' '.join(a[0][max(0, i - 6):i + 8]), '\n  despues:', ' '.join(b[0][max(0, i - 6):i + 8]))
if a[1] != b[1]: ok = False; print('DESCRIPCIONES DE IMAGEN DISTINTAS:', [x for x in a[1] if x not in b[1]], [x for x in b[1] if x not in a[1]])
if sorted(set(a[2])) != sorted(set(b[2])): ok = False; print('ENLACES DISTINTOS:', sorted(set(a[2]) ^ set(b[2])))
print(f'{"MISMO TEXTO" if ok else "OJO"}: {len(a[0])} palabras, {len(a[1])} descripciones de imagen, {len(set(a[2]))} enlaces distintos ({len(a[2])} → {len(b[2])} en total)')
sys.exit(0 if ok else 1)
