# Enlaces cruzados automáticos (22/12/2026). Lo ejecuta interior.py justo antes del mapa del sitio, cuando ya existen todas las páginas.
#  1. En los artículos y las preguntas, la primera vez que sale una palabra del glosario lleva a su definición (sin repetir y con tope).
#  2. Debajo de cada artículo, las preguntas que hablan de él. En cada herramienta, «Lo explico en»: los artículos y preguntas que la enlazan.
#  3. En cada palabra del glosario, dónde sale.
# No toca títulos, enlaces, minutos, la transcripción plegada ni las citas.
_CR_G = [  # (id del glosario, patrón). El orden manda si dos patrones caen en el mismo sitio.
    ('rir', r'repeticiones en (?:la )?rec[aá]mara|repeticiones en reserva|\bRIR\b'), ('1rm', r'\b1RM\b'), ('rpe', r'\bRPE\b'), ('borg', r'escala de Borg'),
    ('sarcopenia', r'\bsarcopenia\b'), ('metaanalisis', r'\bmetaan[aá]lisis\b'), ('ensayo', r'\bensayos? (?:aleatorizado|cl[ií]nico)s?\b|\bdoble ciego\b'), ('placebo', r'\bplacebo\b'),
    ('betabloqueantes', r'\bbetabloqueantes?\b'), ('tendinopatia', r'\btendinopat[ií]as?\b'), ('desentrenamiento', r'\bdesentrenamiento\b'), ('hipertrofia', r'\bhipertrofia\b'),
    ('serie-trabajo', r'\bseries de trabajo\b'), ('sobrecarga', r'\bsobrecarga progresiva\b'), ('deficit', r'\bd[eé]ficit cal[oó]rico\b'), ('sppb', r'\bSPPB\b'), ('habla', r'\bprueba del habla\b'),
    ('recomposicion', r'\brecomposici[oó]n\b'), ('dosis-minima', r'\bdosis m[ií]nima\b'), ('fallo', r'\bal fallo\b|\bfallo muscular\b'), ('tempo', r'\btempo\b'), ('pulso-max', r'\b(?:pulso|frecuencia card[ií]aca) m[aá]xim[oa]\b'), ('volumen', r'\bvolumen semanal\b')]
_CR_D = {g[0]: g for g in GLOS}
assert all(i in _CR_D for i, _ in _CR_G), 'cruces: id de glosario que no existe'
_CR_SALE = {i: [] for i, _ in _CR_G}  # palabra -> páginas donde sale
def _cr_glosa(h, arch, tit, tope=5):
    m = re.search(r'(<article class="art prosa[^"]*">)(.*?)(</article>)', h, re.S)
    if not m: return h
    cu = m.group(2); fin = cu.find('<details class="art-dicho"'); cola = cu[fin:] if fin >= 0 else ''; cu = cu[:fin] if fin >= 0 else cu
    # se parte en trozos: solo se tocan los textos sueltos dentro de <p> y <li>, fuera de enlaces, títulos y resúmenes
    tr = re.split(r'(<a\b.*?</a>|<h[1-6]\b.*?</h[1-6]>|<section class="art-un".*?</section>|<blockquote.*?</blockquote>|<p class="(?:pr-c|art-orig[^"]*)">.*?</p>|<ul class="(?:pr-f|art-cifras)">.*?</ul>|<[^>]+>)', cu, flags=re.S)
    n = 0
    for i, pat in _CR_G:
        for k, t in enumerate(tr):
            if not t or t.startswith('<'): continue
            x = re.search(pat, t, re.I)
            if not x: continue
            _CR_SALE[i].append((arch, tit))
            if n < tope:
                g = _CR_D[i]; tr[k] = t[:x.start()]; tr[k + 1:k + 1] = [f'<a class="gl" href="glosario.html#{i}" title="{_html.escape(g[3], quote=True)}">{x.group(0)}</a>', t[x.end():]]; n += 1
            break
    return h[:m.start(2)] + ''.join(tr) + cola + h[m.end(2):]
_CR_TIT = {a['arch']: a.get('corto') or a['titulo'] for a in ART} | {p['arch']: p['p'] for p in PREG}
_CR_N = 0
# preguntas que enlazan cada artículo, y quién enlaza cada herramienta
_CR_P = {}; _CR_H = {}
for p in PREG:
    for u in p['m']: _CR_P.setdefault(u.split('#')[0], []).append(p)
for a in sorted(ART, key=lambda x: x['fecha'], reverse=True):
    for u in a['rel']: _CR_H.setdefault(u.split('#')[0], []).append((a['arch'], a.get('corto') or a['titulo']))
for a, t in _CR_TIT.items():
    f_ = f'{SAL}/{a}'; h = open(f_, encoding='utf-8').read(); o = h
    h = _cr_glosa(h, a, t)
    if a in _CR_P and a not in {p['arch'] for p in PREG}:
        li = ''.join(f'<li><a href="{p["arch"]}">{_html.escape(p["p"], quote=False)}</a></li>' for p in _CR_P[a][:5])
        blo = f'<div class="art-preg"><h2 id="preguntas">Me lo habéis preguntado</h2><ul>{li}</ul></div>'
        # detrás del texto y antes de la transcripción o de la nota de origen
        k = min(x for x in (h.find('<details class="art-dicho"'), h.find('<p class="art-orig">')) if x > 0); h = h[:k] + blo + h[k:]
    if h != o: open(f_, 'w', encoding='utf-8').write(h); _CR_N += 1
_CR_NH = 0
for u, *_ in HERR_MAS:
    f_ = f'{SAL}/{u}'; l = list(_CR_H.get(u, []))[:3]; q = [(p['arch'], p['p']) for p in _CR_P.get(u, [])][:3]
    if not (l or q) or not os.path.exists(f_): continue
    h = open(f_, encoding='utf-8').read()
    blo = ('<section class="cr-s"><div class="in"><div class="entrada sube"><h2>Lo explico en</h2></div><div class="cr-g">'
           + (f'<div><h3>Para leer</h3><ul>{"".join(f"<li><a href={chr(34)}{x}{chr(34)}>{_html.escape(t, quote=False)}</a></li>" for x, t in l)}</ul></div>' if l else '')
           + (f'<div><h3>Me lo habéis preguntado</h3><ul>{"".join(f"<li><a href={chr(34)}{x}{chr(34)}>{_html.escape(t, quote=False)}</a></li>" for x, t in q)}</ul></div>' if q else '') + '</div></div></section>')
    assert h.count('</main>') == 1, u
    open(f_, 'w', encoding='utf-8').write(h.replace('</main>', blo + '</main>', 1)); _CR_NH += 1
# glosario: dónde sale cada palabra (hasta tres sitios, artículos antes que preguntas)
_h = open(f'{SAL}/glosario.html', encoding='utf-8').read(); _k = 0
for i, l in _CR_SALE.items():
    l = sorted(dict.fromkeys(l), key=lambda x: x[0].startswith('pregunta-'))[:3]
    if not l: continue
    s = '<p class="term-sale"><span>Sale en</span>' + ''.join(f'<a href="{a}">{_html.escape(t, quote=False)}</a>' for a, t in l) + '</p>'
    _n = re.sub(r'(<article class="term[^>]*id="' + re.escape(i) + r'".*?)(<div class="term-pie">)', lambda m: m.group(1) + s + m.group(2), _h, count=1, flags=re.S)
    assert _n != _h, i; _h = _n; _k += 1
open(f'{SAL}/glosario.html', 'w', encoding='utf-8').write(_h)
print('cruces:', _CR_N, 'textos,', _CR_NH, 'herramientas,', _k, 'palabras del glosario')
