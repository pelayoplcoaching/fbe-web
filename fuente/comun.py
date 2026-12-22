# Paso final común (22/12/2026). extras.py, extras2.py y app.py recorren todas las páginas para añadirles lo de siempre, pero los artículos, el mapa,
# el cuerpo, las preguntas y «Tu año» se crean después y se quedaban sin ello. Aquí se completa lo que falte en cualquier página: pestañas de la
# web-app, RSS, manifiesto, ajustes de lectura antes de pintar e ilustraciones de luz.js, y las migas de pan para los buscadores.
_CM = 0
for _f in glob.glob(f'{SAL}/*.html'):
    _b = os.path.basename(_f); _t = open(_f, encoding='utf-8').read(); _n = _t
    if '</body>' not in _n or 'http-equiv="refresh"' in _n: continue
    if 'id="tabs"' not in _n:
        _n = _n.replace('</body>', tabs_html(_b) + '</body>', 1)
        if _b not in TAB_VENTA: _n = _rp.sub(r'<body class="', '<body class="con-tabs ', _n, count=1) if '<body class="' in _n else _n.replace('<body', '<body class="con-tabs"', 1)
    if _RSS not in _n: _n = _n.replace('</head>', _RSS + '</head>', 1)
    if _MAN not in _n: _n = _n.replace('</head>', _MAN + _LECT + '</head>', 1)
    if _IMG_JS and 'data-fbe-img=' not in _n: _n = re.sub(r'<html(\s|>)', lambda m: f'<html data-fbe-img="{" ".join(_IMG_JS)}"' + m.group(1), _n, count=1)
    if '"BreadcrumbList"' not in _n and _b not in ('index.html', '404.html') and not _b.startswith(('gracias', 'pedir-plaza')):
        _m = re.search(r'<span class="miga">(.*?)</span>', _n, re.S)
        if _m:
            _els = [{'@type': 'ListItem', 'position': k, 'name': _txt(x), 'item': WEB + ('' if u == 'index.html' else u)} for k, (u, x) in enumerate(re.findall(r'<a href="([^"]+)"[^>]*>(.*?)</a>', _m.group(1)), 1)]
            _tt = re.search(r'<title>(.*?)(?: · Fuerza Basada en Evidencia)?</title>', _n, re.S)
            _els.append({'@type': 'ListItem', 'position': len(_els) + 1, 'name': _txt(_tt.group(1)), 'item': WEB + _b})
            _n = _n.replace('</head>', '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': _els}, ensure_ascii=False) + '</script></head>', 1)
    if _n != _t: open(_f, 'w', encoding='utf-8').write(_n); _CM += 1
print('común:', _CM, 'páginas completadas')
