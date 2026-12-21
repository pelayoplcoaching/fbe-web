# Lo que dice Pelayo en cada video, por escrito (21/12/2026). Lo usan interior.py (buscador y paginas de cada video).
# dicho/subtitulos.txt: subtitulos automaticos de YouTube tal cual (@@id y lineas m:ss~texto), leidos en su Chrome.
# dicho/arreglos.txt: correcciones de lo que el subtitulo oye mal. Ver dicho/LEEME.md.
# DICHO[id] = [(segundo, frase), ...]. `python3 dicho.py` revisa: correcciones que no encajan en nada y huecos.
import re as _dre, os as _dos
_DD = _dos.path.join(_dos.path.dirname(_dos.path.abspath(__file__)) if '__file__' in globals() else '.', 'dicho')
if not _dos.path.isdir(_DD): _DD = 'dicho'

def _d_seg(t):
    n = [int(x) for x in t.split(':')]
    return n[0] * 3600 + n[1] * 60 + n[2] if len(n) == 3 else n[0] * 60 + n[1]

def dicho_lee():
    crudo, act = {}, None
    for l in open(f'{_DD}/subtitulos.txt', encoding='utf-8'):
        l = l.rstrip('\n')
        if l.startswith('@@'): act = crudo.setdefault(l[2:].strip(), []); continue
        m = _dre.match(r'(\d+:\d\d(?::\d\d)?)~(.*)$', l)
        if m and act is not None: act.append((_d_seg(m[1]), m[2]))
    regla = []
    for l in open(f'{_DD}/arreglos.txt', encoding='utf-8'):
        l = l.rstrip('\n')
        if not l or l.startswith('#'): continue
        # el patron puede llevar barras: el video es hasta la primera y el cambio, desde la ultima
        a = l.index('|'); b = l.rindex('|')
        regla.append([l[:a], _dre.compile(l[a + 1:b]), l[b + 1:], 0])
    return crudo, regla

def dicho_frases(lineas, vid, regla):
    tx, tm = '', []                       # texto seguido y el segundo de cada letra
    for s, t in lineas:
        t = t.strip()
        if not t: continue
        if tx: tx += ' '; tm.append(s)
        # reparte los segundos de la linea entre sus letras (la siguiente linea marca el final)
        tx += t; tm += [s] * len(t)
    # dentro de cada linea, el segundo avanza hasta la siguiente
    i = 0
    while i < len(tm):
        j = i
        while j < len(tm) and tm[j] == tm[i]: j += 1
        fin = tm[j] if j < len(tm) else tm[i] + 6
        for k in range(i, j): tm[k] = tm[i] + (fin - tm[i]) * (k - i) / max(1, j - i)
        i = j
    for r in regla:
        if r[0] not in ('*', vid): continue
        sal, st, pos = [], [], 0
        for m in r[1].finditer(tx):
            n = m.expand(r[2]); r[3] += 1
            sal.append(tx[pos:m.start()]); st += tm[pos:m.start()]
            sal.append(n); st += [tm[m.start()] if m.start() < len(tm) else 0] * len(n)
            pos = m.end()
        if pos: sal.append(tx[pos:]); st += tm[pos:]; tx = ''.join(sal); tm = st
    out, i = [], 0
    for m in _dre.finditer(r'.+?(?:[.?!…]+["»)]*(?=\s|$)|$)', tx):
        f = m[0].strip()
        if not f: continue
        ini = m.start() + (len(m[0]) - len(m[0].lstrip()))
        f = _dre.sub(r'\s+', ' ', f)
        # frases muy cortas, con la siguiente
        if out and len(out[-1][1]) < 45 and not out[-1][1].endswith('?'): out[-1] = (out[-1][0], out[-1][1] + ' ' + f)
        else: out.append((int(tm[ini]), f))
    return [(s, f[0].upper() + f[1:]) for s, f in out]

_crudo, _regla = dicho_lee()
DICHO = {v: dicho_frases(l, v, _regla) for v, l in _crudo.items()}

if __name__ == '__main__':
    import json, sys
    vids = [v['id'] for v in json.load(open('videos.json', encoding='utf-8'))]
    print('videos sin texto:', [v for v in vids if v not in DICHO] or 'ninguno')
    print('frases:', sum(map(len, DICHO.values())), '| letras:', sum(len(f) for v in DICHO.values() for _, f in v))
    nada = [f'{r[0]} {r[1].pattern}' for r in _regla if not r[3]]
    print(f'correcciones que no encajan ({len(nada)}):'); print('\n'.join(nada))
