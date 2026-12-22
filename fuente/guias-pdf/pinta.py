#!/usr/bin/env python3
"""Pinta una guía con la marca nueva: python3 pinta.py <id|todas> [carpeta de salida]. Lee datos/<id>.json (el texto) y guias.json (portada, archivo, enlace).
Escribe el HTML y llama a pdf.mjs, que lo reparte en páginas A4 y saca el PDF."""
import base64, html, json, os, re, subprocess, sys
import io
from PIL import Image, ImageChops, ImageOps
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(os.path.dirname(AQUI))
FICHAS = json.load(open(AQUI + '/guias.json', encoding='utf-8'))
LOBO = re.search(r'<path fill-rule="evenodd" d="([^"]+)"', open(RAIZ + '/index.html', encoding='utf-8').read()).group(1)
SVG = f'<svg viewBox="150 82 954 1092" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="{LOBO}"/></svg>'
NOCHE = '#1e1548'
SIGLAS = set('FDA TSH NASEM KCAL HDL GGT FBE DE LDL HTA IMC UVI GLP-1 EFIM OMS BCAA HMB CLA II RMN DXA ESC EAS ADA PCR'.split()) - {'DE', 'KCAL'}
def e(t): return html.escape(t, quote=False)
def mk(t):  # **negrita**, *cursiva*, doi con enlace
    t = e(t); t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t); t = re.sub(r'(?<!\*)\*([^*]+?)\*(?!\*)', r'<i>\1</i>', t)
    t = re.sub(r'\bdoi: ?(10\.[^\s<]+?)([.,;]?)(?=\s|$|<|\))', lambda m: f'<a href="https://doi.org/{m[1]}">doi: {m[1]}</a>{m[2]}', t)
    t = re.sub(r'\b(PMC\d{5,})', r'<a href="https://pmc.ncbi.nlm.nih.gov/articles/\1/">\1</a>', t)
    t = re.sub(r'\^\{(\w+)\}', r'<sup>\1</sup>', t); W = 'https://fuerzabasadaenevidencia.com/'
    for k, u in (('Puesta a punto', W + 'puesta-a-punto.html'), ('Pauta Activa', W + 'pauta-activa.html'), ('calculadora de proteína FBE', 'https://calculadoradeproteina.fuerzabasadaenevidencia.com/')): t = t.replace(k, f'<a href="{u}">{k}</a>')
    return t
def caps(t): l = re.sub(r'\([^)]*\)|[^A-Za-zÁÉÍÓÚÑáéíóúñ]', '', t); return len(l) > 3 and l == l.upper()
def frase(t):  # MAYÚSCULAS -> frase normal, respetando siglas y lo que ya va en minúsculas
    m = re.match(r'^([^:]{4,}): (.+)$', t)
    if not caps(t): return frase(m[1]) + ': ' + m[2] if m and caps(m[1]) else t
    r = re.sub(r"(?<![A-Za-zÁÉÍÓÚÜÑáéíóúñü0-9])[A-ZÁÉÍÓÚÜÑ][A-ZÁÉÍÓÚÜÑ\-0-9]*(?![a-záéíóúñü])", lambda m: m[0] if m[0] in SIGLAS else m[0].lower(), t)
    r = re.sub(r'^([^A-Za-zÁÉÍÓÚÑáéíóúñ]*)([a-záéíóúñ])', lambda m: m[1] + m[2].upper(), r); r = re.sub(r'((?<!\.)[.?!]["”’]?\s+["“¿¡]*)([a-záéíóúñ])', lambda m: m[1] + m[2].upper(), r)
    return re.sub(r'\bvitamina d\b', 'vitamina D', r, flags=re.I)
def cab(t): return ' — '.join(frase(x) if len(re.sub(r'[^A-Za-z]', '', x)) > 5 else x for x in t.split(' — '))
def titulo(t):  # «EL ESTUDIO — Momma 2022: …» -> antetítulo + título + apunte
    t = t.strip(); n = ''; ante = ''; sub = ''
    m = re.match(r'^(\d{1,2})(?: ·|\.) (.+)$', t)
    if m: n, t = m[1], m[2]
    m = re.match(r'^((?:PASO|NIVEL|CORRECCIÓN) \d)\s*(?:·|—)\s*(.+)$', t)
    if m: ante, t = m[1], m[2]
    P = [x.strip() for x in t.split(' — ')]
    if len(P) > 1 and caps(P[0]) and len(P[0]) <= 32 and not n and not ante and not P[0].startswith('“'): ante, P = P[0], P[1:]
    t = frase(P[0]); sub = ' — '.join(P[1:]); t = t[:1].upper() + t[1:]
    if sub: sub = sub[:1].upper() + sub[1:]
    return (f'<span class="num">{n}</span>' if n else '') + '<div class="tt">' + (f'<span class="ante">{e(ante)}</span>' if ante else '') + f'<h4>{mk(t)}</h4>' + (f'<span class="apunte">{mk(sub)}</span>' if sub else '') + '</div>'
CHIP = {'VERDE': 'v', 'ÁMBAR': 'a', 'AMBAR': 'a', 'ROJO': 'r', 'Verde': 'v', 'Ámbar': 'a', 'Rojo': 'r'}
def celda(c, j):
    m = re.match(r'^\*\*(VERDE|ÁMBAR|ROJO|Verde|Ámbar|Rojo)\*\*(.*)$', c, re.S)
    if m: return f'<span class="chip {CHIP[m[1]]}">{m[1].capitalize()}</span>{mk(m[2])}'
    if re.fullmatch(r'_[_ ]{3,}', c.strip()): return '<span class="hueco"></span>'
    return re.sub(r'\[ ?\]', '<span class="casilla"></span>', mk(c))
def tabla(b):
    F = b['filas']; n = max(map(len, F)); an = b.get('an') or [round(100 / n)] * n; hoja = any(re.fullmatch(r'_[_ ]{3,}', c.strip()) for c in F[-1])
    h = f'<table class="tb n{n}{" hoja" if hoja else ""}"><colgroup>' + ''.join(f'<col style="width:{a}%">' for a in an) + '</colgroup>'
    if b.get('cab'): h += '<thead><tr>' + ''.join(f'<th scope="col">{e(c)}</th>' for c in F[0]) + '</tr></thead>'; F = F[1:]
    return h + '<tbody>' + ''.join('<tr>' + ''.join(f'<td>{celda(c, j)}</td>' for j, c in enumerate(f)) + '</tr>' for f in F) + '</tbody></table>'
def lista(y): return '<ul class="marcas">' + ''.join(f'<li><span class="casilla"></span>{mk(x.strip())}</li>' for x in y.split('[ ]') if x.strip()) + '</ul>'
def bloques(G):
    H = []; B = G['bloques']; sec = None; ref = 0; enref = False
    for i, b in enumerate(B):
        t = b['t']
        if t == 'sec': sec = re.search(r'\d+', b['x'])[0]; continue
        if t == 'h2':
            sub = B[i + 1]['x'] if i + 1 < len(B) and B[i + 1]['t'] == 'sub' else ''; enref = b['x'].lower().startswith('referencia')
            H.append(f'<header class="sec{"" if sec else " sin"}" data-t="{e(b["x"])}" data-n="{sec or ""}">' + (f'<span class="gris" aria-hidden="true">{sec}</span><p class="pildora"><b>{sec}</b>Sección {sec}</p>' if sec else '<p class="pildora">' + ('Fuentes' if enref else 'Además') + '</p>') + f'<h2>{e(cab(b["x"]))}</h2>' + (f'<p class="sub">{mk(sub)}</p>' if sub else '') + '</header>'); sec = None; continue
        if t == 'sub': continue
        if t == 'caja':
            P = b['p']; col = b['col']; x = P[0][1]
            if x.startswith('VEREDICTO'): H.append(f'<section class="caja veredicto"><span class="ante">Veredicto</span><p>{mk(re.sub(r"^VEREDICTO[.:]? *", "", x))}</p>' + ''.join(f'<p>{mk(y)}</p>' for _, y in P[1:]) + '</section>'); continue
            tit = titulo(x) if P[0][0] == 'tit' else ''; nn = re.match(r'^<span class="num">(\d+)<', tit); H.append(f'<section class="caja {col}{"" if tit else " st"}"' + (f' data-c="{nn[1]}"' if nn else '') + '>' + tit + ''.join(lista(y) if y.count('[ ]') > 2 else f'<p>{mk(y)}</p>' for _, y in (P[1:] if tit else P)) + '</section>'); continue
        if t == 'cita' and b['p'][0][1].startswith('VEREDICTO'): H.append(f'<section class="caja veredicto"><span class="ante">Veredicto</span><p>{mk(re.sub(r"^VEREDICTO[.:]? *", "", b["p"][0][1]))}</p>' + ''.join(f'<p>{mk(y)}</p>' for _, y in b['p'][1:]) + '</section>'); continue
        if t == 'cita': H.append('<section class="cita">' + ''.join(f'<p>{mk(y)}</p>' for _, y in b['p']) + '</section>'); continue
        if t == 'tabla': H.append(tabla(b)); continue
        if t == 'llevar': H.append('<div class="llevar">' + ''.join(f'<div><h4>{mk(a)}</h4><p>{mk(z)}</p></div>' for a, z in b['cel']) + '</div>'); continue
        if t == 'h3': H.append('<h3>' + mk(re.sub(r'^(\d) · ', r'\1. ', b['x'])) + '</h3>'); continue
        if t == 'ref' and enref: ref += 1; nota = B[i + 1]['x'] if i + 1 < len(B) and B[i + 1]['t'] == 'nota' else ''; H.append(f'<div class="ref"><span>{ref}</span><div><p>{mk(b["x"])}</p>' + (f'<p class="n">{mk(nota)}</p>' if nota else '') + '</div></div>'); continue
        if t == 'nota' and enref and B[i - 1]['t'] == 'ref': continue
        if t == 'cierre': H.append('<section class="cierre">' + f'<h3>{mk(b["p"][0])}</h3>' + ''.join(f'<p>{mk(y)}</p>' for y in b['p'][1:] if 'Confianza, esfuerzo y compromiso' not in y) + '</section>'); continue
        H.append(f'<p class="{"nota" if t in ("nota", "ref") else "tx"}">{mk(b["x"])}</p>')
    return H
def b64(r): return base64.b64encode(open(r, 'rb').read()).decode()
def jpg(im, q=84): b = io.BytesIO(); im.convert('RGB').save(b, 'JPEG', quality=q, subsampling=0); return base64.b64encode(b.getvalue()).decode()
def ilustra(r):  # la imagen ya fundida con el fondo noche: así el PDF pesa poco y se ve igual en todos los visores (nada de máscaras ni mezclas)
    im = Image.open(r).convert('RGB'); w, h = im.size; N = tuple(int(NOCHE[k:k + 2], 16) for k in (1, 3, 5)); fondo = Image.new('RGB', im.size, N)
    im = ImageChops.lighter(im, fondo); m = Image.radial_gradient('L').resize((w, h)).point([255 if v / 180.3 * 1.4142 < .58 else max(0, round(255 * (1 - (v / 180.3 * 1.4142 - .58) / .42))) for v in range(256)])
    return jpg(Image.composite(im, fondo, m))
def pinta(i, sale):
    G = json.load(open(f'{AQUI}/datos/{i}.json', encoding='utf-8')); F = FICHAS[i]
    sub = F.get('sub') or re.sub(r'^\((.*)\)$', r'\1', G['sub']); sub = sub[:1].upper() + sub[1:]; sub += '' if sub.endswith('.') else '.'
    S = [(cab(b['x']), (re.search(r'\d+', B['x'])[0])) for B, b in zip(G['bloques'], G['bloques'][1:]) if B['t'] == 'sec' and b['t'] == 'h2']
    if len(S) < 3: S = [(re.sub(r' \(\d+ comentarios\)$', '', re.sub(r'^\d+ · ', '', b['p'][0][1])), re.match(r'\d+', b['p'][0][1])[0]) for b in G['bloques'] if b['t'] == 'caja' and re.match(r'^\d+ · ', b['p'][0][1])]
    ind = ''.join(f'<li data-ir="{n}"><b>{n}</b><span>{e(t)}</span><i></i></li>' for t, n in S)
    cita = f'<section class="cita grande"><p>{mk(G["cita"].strip("“”"))}</p></section>' if G.get('cita') else ''
    cam = ('<section class="caja cambios"><span class="ante">Qué ha cambiado en esta edición</span><ul>' + ''.join(f'<li>{mk(c)}</li>' for c in F['cambios']) + '</ul></section>') if F.get('cambios') else ''
    fin = f'''<section class="autor"><img src="data:image/jpeg;base64,{jpg(ImageOps.fit(Image.open(RAIZ + '/' + FICHAS['_foto']).convert('RGB'), (260, 260), centering=(.5, .2)))}" alt="Pelayo Fernández Cidón"><div><h3>Pelayo Fernández Cidón</h3><p>Médico internista y entrenador. Nutrición clínica.</p><p class="en">{'' .join(f'<a href="https://fuerzabasadaenevidencia.com/{u}">{e(t)}</a>' for t, u in F['sigue'])}<a href="https://fuerzabasadaenevidencia.com/boletin.html">El boletín de los domingos</a></p><p class="n">Esta guía es información general, no una prescripción para tu caso. Si tienes una enfermedad o tomas medicación, consúltalo con tu médico.</p></div></section>'''
    H = bloques(G); prim = next(k for k, h in enumerate(H) if h.startswith('<header'))
    doc = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{e(G['titulo'])}</title><meta name="author" content="Pelayo Fernández Cidón"><style>@font-face{{font-family:Archivo;src:url(data:font/woff2;base64,{b64(RAIZ + '/img/archivo.woff2')}) format("woff2");font-weight:100 900}}{open(AQUI + '/guia.css', encoding='utf-8').read()}</style></head><body data-pie="{e(F.get('corto') or G['titulo'])}">
<div class="pag portada"><img class="ilu" src="data:image/jpeg;base64,{ilustra(RAIZ + '/img/' + F['img'] + '.webp')}" alt=""><header><span class="marca">{SVG}Fuerza Basada en Evidencia</span><span class="gratis">Guía gratuita</span></header>
<div class="abajo"><p class="ante">{e(F.get('ante', 'Guía del vídeo'))}</p><h1>{e(G['titulo'])}</h1><p class="sub">{mk(sub)}</p><div class="indice{" dos" if len(S) > 9 else ""}"><p>Dentro de esta guía · <span id="tot"></span> páginas</p><ol>{ind}</ol></div><p class="meta">{e(FICHAS['_firma'])}<br>{e(re.sub(r'^Guía (de evidencia )?del vídeo · ', '', G['meta']))}</p></div></div>
<div id="fuente">{cita}{''.join(H[:prim])}{cam}{''.join(H[prim:])}{fin}</div><template id="lobo">{SVG}</template></body></html>'''
    os.makedirs(sale, exist_ok=True); r = f'{sale}/{F["archivo"]}'; open(r + '.html', 'w', encoding='utf-8').write(doc)
    subprocess.run(['node', AQUI + '/pdf.mjs', r + '.html', r + '.pdf'], check=True)
if __name__ == '__main__':
    sale = sys.argv[2] if len(sys.argv) > 2 else '/tmp/guias'; L = [k for k in FICHAS if k[0] != '_'] if sys.argv[1] == 'todas' else sys.argv[1].split(',')
    for i in L: pinta(i, sale)
