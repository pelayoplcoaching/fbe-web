# Deja seis redondeos en los estilos de la web (22/12/2026, punto 1 de las 150 mejoras).
# Uso: python3 redondeos.py [--escribe]   (sin --escribe solo cuenta)
import re, sys, collections
F = ['estilo3', 'estilo4', 'estilo5', 'sitio', 'futuro', 'app', 'bella', 'dic']
def paso(r):
    for tope, v in ((.25, '.2rem'), (.5, '.4rem'), (.8, '.7rem'), (1.2, '1rem'), (1.7, '1.4rem'), (3, '2rem')):
        if r <= tope: return v
    return None
def ficha(m, en_calc=False):
    x = float(m.group(1)); u = m.group(2)
    if x == 0 or (u == 'px' and (x >= 40 or en_calc)): return m.group(0)
    return paso(x / 16 if u == 'px' else x) or m.group(0)
def valor(m):
    v = m.group(2)
    if re.search(r'clamp\(|var\(|min\(|max\(|em\b(?<!rem)', v): return m.group(0)
    if 'calc(' in v: nv = re.sub(r'(\d*\.?\d+)(rem)\b', lambda k: ficha(k, True), v)
    else: nv = re.sub(r'(\d*\.?\d+)(rem|px)\b', ficha, v)
    return m.group(1) + nv
RE = re.compile(r'(border(?:-(?:top|bottom|start|end)-(?:left|right|start|end))?-radius:\s*)([^;}]+)')
antes = collections.Counter(); despues = collections.Counter(); cambios = 0
for f in F:
    s = open(f + '.css', encoding='utf-8').read()
    for m in RE.finditer(s): antes[m.group(2).strip()] += 1
    n = RE.sub(valor, s); cambios += sum(1 for a, b in zip(RE.findall(s), RE.findall(n)) if a != b)
    for m in RE.finditer(n): despues[m.group(2).strip()] += 1
    if '--escribe' in sys.argv and n != s: open(f + '.css', 'w', encoding='utf-8').write(n)
print('distintos antes', len(antes), 'despues', len(despues), 'declaraciones cambiadas', cambios)
print(sorted(despues.items(), key=lambda x: -x[1])[:40])
