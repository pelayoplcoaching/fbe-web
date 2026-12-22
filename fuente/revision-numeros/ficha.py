# Fichas de la Revisión de evidencia en HTML. Lo usan revista.py (número abierto, dentro del generador) y cifrar.py (números de pago).
import html as _rh, math as _rm, re as _rr
RV_N = {'ALTA': ('alta', 'Alta', 3), 'MODERADA': ('mod', 'Moderada', 2), 'BAJA': ('baja', 'Baja', 1)}
def rv_cert(k): c, t, n = RV_N[k]; return f'<span class="rv-c rv-{c}"><i aria-hidden="true">{"●" * n}<s>{"●" * (3 - n)}</s></i><span class="oculto">Certeza </span>{t}</span>'
def rv_in(t):
    t = _rh.escape(t, quote=False)
    t = _rr.sub(r'(\d) (%|kg|g/kg|mmHg|W|m|mg)(?!\w)', '\\1\u00a0\\2', t); t = t.replace('IC 9', 'IC\u00a09')
    t = _rr.sub(r'\{?\b(ALTA|MODERADA|BAJA)\b\}?', lambda m: f'<b class="rv-t rv-{RV_N[m.group(1)][0]}">{RV_N[m.group(1)][1]}</b>', t)
    t = _rr.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    return _rr.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: f'<a href="{m.group(2)}"' + (' rel="noopener"' if m.group(2).startswith('http') else '') + f'>{m.group(1)}</a>', t)
def rv_barras(g):
    mx = g.get('max') or max(x[1] for x in g['f'])
    return f'<div class="rv-g"><h4>{rv_in(g["t"])}</h4><ul class="rv-b">' + ''.join(f'<li class="rv-{k}"><span>{_rh.escape(a)}</span><i style="--w:{v / mx * 100:.1f}%"></i><b>{_rh.escape(b)}</b></li>' for a, v, b, k in g['f']) + '</ul>' + (f'<p class="rv-no">{rv_in(g["nota"])}</p>' if g.get('nota') else '') + '</div>'
def rv_efecto(g):
    def x(v): return max(0, min(100, (_rm.log(v / g['min']) / _rm.log(g['max'] / g['min']) if g.get('log') else (v - g['min']) / (g['max'] - g['min'])) * 100))
    m = ''.join(f'<u class="rv-{k}" style="--x:{x(v):.1f}%"></u>' for v, k, _ in g['m'])
    f = ''.join(f'<li><span>{_rh.escape(a)}</span><b>{_rh.escape(t)}</b><i class="rv-z" aria-hidden="true">{m}<em style="--a:{x(lo):.1f}%;--b:{x(hi) - x(lo):.1f}%"></em><strong style="--x:{x(v):.1f}%"></strong></i></li>' for a, v, lo, hi, t in g['f'])
    l = f'<p class="rv-l"><span>{g["x"][0]}</span>' + ('<span>' + '</span><span>'.join(g['lados']) + '</span>' if g.get('lados') else '') + f'<span>{g["x"][1]}</span></p>'
    return f'<div class="rv-g"><h4>{rv_in(g["t"])}</h4><ul class="rv-e">{f}</ul>{l}<p class="rv-m">' + ''.join(f'<span class="rv-{k}">{_rh.escape(t)}</span>' for _, k, t in g['m']) + '</p>' + (f'<p class="rv-no">{rv_in(g["nota"])}</p>' if g.get('nota') else '') + '</div>'
def rv_ficha(n, i, f, base=''):
    im = f'<img class="rv-im" src="{base}{f["img"][0]}" alt="{_rh.escape(f["img"][1], quote=True)}" width="1096" height="548" loading="{"eager" if i == 1 else "lazy"}" decoding="async">' if f.get('img') else ''
    doi = f['doi']; url = 'https://doi.org/' + doi
    ca = (rv_barras(f['barras']) if f.get('barras') else '') + (('<ul class="rv-fl">' + ''.join(f'<li><span>{_rh.escape(a)}</span><b class="rv-{k}">{_rh.escape(b)}</b></li>' for a, b, k in f['flechas']) + '</ul>') if f.get('flechas') else '') + (rv_efecto(f['efecto']) if f.get('efecto') else '')
    ap = f'<div class="rv-ap"><h3>Otro estudio del mes</h3><p>{rv_in(f["aparte"])}</p></div>' if f.get('aparte') else ''
    return f'''<article class="rv-f" id="n{n}-f{i}">{im}<div class="rv-p"><p class="rv-ch"><span>Ficha {i}</span><span>{_rh.escape(f["tema"])}</span><span>{_rh.escape(f["tipo"])}</span>{rv_cert(f["nivel"])}</p>
<h2>{_rh.escape(f["titulo"])}</h2><p class="rv-fu">{_rh.escape(f["fuente"])}</p>
<dl class="rv-te">{"".join(f"<div><dt>{_rh.escape(a)}</dt><dd>{rv_in(b)}</dd></div>" for a, b in f["tecnica"])}</dl>
<div class="rv-ci"><p><b>{_rh.escape(f["cifra"])}</b><span>{rv_in(f["cifra_txt"])}</span></p>{ca}</div>
<h3>Qué hicieron</h3><p>{rv_in(f["hicieron"])}</p><h3>Qué encontraron</h3><p>{rv_in(f["encontraron"])}</p>{ap}
<div class="rv-cf"><h3>Cuánto fiarse</h3><p>{rv_in(f["fiarse"])}</p></div>
<div class="rv-qc"><h3>Qué cambia</h3><p>{rv_in(f["cambia"])}</p></div>
<p class="rv-do"><a class="btn peq hueco" href="{url}" rel="noopener">Leer el estudio</a><small>DOI {_rh.escape(doi)}</small></p></div></article>'''
def rv_plano(f): return ' '.join(str(f.get(k, '')) for k in ('tema', 'tipo', 'titulo', 'fuente', 'cifra_txt', 'hicieron', 'encontraron', 'aparte', 'fiarse', 'cambia')) + ' ' + ' '.join(f['frase'])
def rv_norma(t):
    import unicodedata as u
    t = _rr.sub(r'\]\([^)]+\)|[*{}\[\]]', ' ', t); t = u.normalize('NFD', t.lower()); t = ''.join(c for c in t if not u.combining(c))
    v = {}
    for p in _rr.findall(r'[a-z0-9]{3,}', t): v[p] = 1
    return ' '.join(v)
def rv_tarjeta(n, i, f, url, base=''):
    im = f'<img src="{base}{f["img"][0]}" alt="" width="548" height="274" loading="lazy" decoding="async">' if f.get('img') else ''
    return f'<li class="rv-ta" data-c="{RV_N[f["nivel"]][0]}" data-b="{rv_norma(rv_plano(f))}"><a href="{url}">{im}<span class="rv-ch"><span>N.º {n}</span><span>{_rh.escape(f["tema"])}</span></span><b>{_rh.escape(f["titulo"])}</b><small>{_rh.escape(f["fuente"].split(" · ")[0])}</small>{rv_cert(f["nivel"])}</a></li>'
def rv_glosario(g): return '<details class="rv-gl"><summary>Glosario de este número</summary><dl>' + ''.join(f'<dt>{_rh.escape(a)}</dt><dd>{_rh.escape(b[0].upper() + b[1:])}</dd>' for a, b in g) + '</dl></details>'
def rv_manana(d):
    return '<div class="rv-ma"><h3>Para mañana</h3><div>' + ''.join(f'<div><h4>{_rh.escape(t)}</h4><ul>' + ''.join(f'<li>{rv_in(x)} <a href="#n{d["n"]}-f{i}">Ficha\u00a0{i}</a></li>' for x, i in xs) + '</ul></div>' for t, xs in d['manana']) + '</div></div>' if d.get('manana') else ''
def rv_numero(d, base=''):
    return rv_manana(d) + ''.join(rv_ficha(d['n'], i, f, base) for i, f in enumerate(d['fichas'], 1)) + f'<blockquote class="rv-hi"><p>{_rh.escape(d["hilo"])}</p></blockquote><p class="rv-ce">{rv_in(d["cierre"])}</p>' + rv_glosario(d['glosario'])
