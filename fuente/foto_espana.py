# ===== fuerza-espana.html (24/12/2026): «Radiografía de la fuerza en España» =====
# Encargo de Pelayo (24/12, 07:33): «la página de la foto de la fuerza en España para nuestra página web a modo de artículo». A las 08:13 le cambió el título:
# «Radiografía de la fuerza», «que queda mucho mejor con nuestro punto de vista médico». Los nombres de los archivos siguen siendo foto-espana.
# Todas las cifras salen de ext/esde-fuerza.json (tablas del INE de la Encuesta de Salud de España). El texto y las gráficas las leen de ahí: si salen datos
# nuevos, se cambia ese archivo y se repasa el texto (los assert avisan de lo que deja de cuadrar).
# Reglas del texto: nada de causas (la encuesta no las da), siempre «lo que la gente dice que hace», y las comunidades sin clasificación, por el margen de error.
# Imágenes propias: entran solas si existen en web-img/ (web-fuerza-espana, fe-mancuernas, fe-botas, fe-silla). Prompts en el doc «claude/foto-fuerza-imagenes-prompts.md».
# Lo ejecuta interior.py después de fuerza45.py. Estilos al final de equi.css («LA FOTO DE LA FUERZA»), prefijo fe-. Prueba: pruebas/foto-espana.mjs.
FE = 'fuerza-espana.html'
_fe = json.load(open('ext/esde-fuerza.json', encoding='utf-8')); _FA = _fe['edad']
def _fr(x): return int(x + .5)
def _fe4(v):  # de cinco tramos a cuatro (ninguno, 1-2, 3-4, 5 o más) que sumen 100 personas; «ninguno» es siempre su redondeo
    g = [v[0], v[1], v[2], v[3] + v[4]]; r = [_fr(g[0])] + [int(x) for x in g[1:]]; orden = sorted((1, 2, 3), key=lambda i: g[i] - int(g[i]), reverse=True)
    for i in range(100 - sum(r)): r[orden[i]] += 1
    assert sum(r) == 100, v; return r
_FS = [('t', 'Todos'), ('m', 'Mujeres'), ('h', 'Hombres')]; _FE = [('total', 'Todas'), ('15', '15 a 24'), ('25', '25 a 44'), ('45', '45 a 64'), ('65', '65 o más')]
def _fbot(k, L, s, et): return f'<div class="gf-op" role="group" aria-label="{et}" data-op="{k}">' + ''.join(f'<button type="button" data-v="{v}" aria-pressed="{str(v == s).lower()}">{t}</button>' for v, t in L) + '</div>'
_f0 = _fe4(_FA['t']['total'])
def _fgente(r):  # primero quien entrena más; al final, quien no hace ningún día
    k = [k for k in (3, 2, 1, 0) for _ in range(r[k])]
    return ('<svg class="fe-cien" viewBox="0 0 400 128" aria-hidden="true"><defs><g id="fe-p"><circle cx="10" cy="5.500" r="4.600"/><path d="M1.800 22.500c0-6.600 3.300-10.900 8.200-10.900s8.200 4.300 8.200 10.900z"/></g></defs>'
            + ''.join(f'<use href="#fe-p" x="{i % 20 * 20}" y="{i // 20 * 26}" data-k="{x}"/>' for i, x in enumerate(k)) + '</svg>')
_FLEY = [(0, 'Ningún día'), (1, '1 o 2 días'), (2, '3 o 4 días'), (3, '5 o más días')]
_FTAB = {s: {e: _fe4(v) for e, v in g.items()} for s, g in _FA.items()}
_fe_p = lambda v: _gf_n(v, 1) + ' %'
_FTE = '<a href="https://www.ine.es/jaxi/Tabla.htm?tpx={}&amp;L=0" rel="noopener">{}</a>'
_FQ = 'INE y Ministerio de Sanidad, Encuesta de Salud de España 2025. '
_FG = {}
_FMINI = {g: _todas(*[f'fe-{g}-{x}' for x in l]) for g, l in {'ed': ('15', '25', '45', '65', 'total'), 'es': ('basicos', 'intermedios', 'superiores'), 'ge': ('sentarse', 'vestirse', 'asearse'), 'ej': ('mover', 'fuerza')}.items()}
def _fmi(g, x, clase='fe-ic'): return ilus(f'fe-{g}-{x}', clase) if _FMINI[g] else ''
# 1. la foto: cien personas
_FG['foto'] = _gf('foto', 'De cada 100 personas, cuántas entrenan la fuerza', 'Días a la semana, en su tiempo libre. Elige tu grupo',
    _fbot('s', _FS, 't', 'Hombres o mujeres') + _fbot('e', _FE, 'total', 'Edad')
    + f'{_fgente(_f0)}<p class="gf-r" role="status"><b>{_f0[0]}</b> de cada 100 no hacen fuerza ningún día</p>'
    + '<ul class="fe-ley">' + ''.join(f'<li data-k="{k}"><i aria-hidden="true"></i><span>{t}</span><b>{_f0[k]}</b></li>' for k, t in _FLEY) + '</ul>'
    + '<script type="application/json" class="fe-dat">' + json.dumps(_FTAB, separators=(',', ':')) + '</script>',
    _FQ + _FTE.format(81866, 'Tabla 81866'), ('Grupo', 'Ninguno', '1 o 2', '3 o 4', '5 o 6', '7'),
    [(f'{ns}, ' + ('todas las edades' if e == 'total' else ne),) + tuple(_fe_p(x) for x in _FA[s][e]) for s, ns in _FS for e, ne in _FE],
    'Es lo que cada persona dice que hace, no lo que se ha medido.')
# 2. por edad: hombres y mujeres
_fk = ['15', '25', '45', '65']
def _fx(i): return 34 + i * 84
def _fy(p): return 150 - p / 80 * 132
def _flin(s, c, arr):
    P = [(_fx(i), _FA[s][k][0]) for i, k in enumerate(_fk)]
    return (f'<path class="gf-l{c}" d="M{" L".join(f"{x:.1f} {_fy(v):.1f}" for x, v in P)}"/>' + ''.join(f'<circle class="gf-pt{c}" cx="{x:.1f}" cy="{_fy(v):.1f}" r="5"/><text class="gf-m{c}" x="{x:.1f}" y="{_fy(v) + (-11 if arr else 18):.1f}" text-anchor="middle">{_fr(v)}</text>' for x, v in P))
_FG['edades'] = _gf('edades', 'A partir de los 45, casi empatados', 'De cada 100 personas, cuántas no hacen fuerza ningún día',
    f'<div class="gf-c"><svg viewBox="0 0 320 184" aria-hidden="true"><path class="gf-eje" d="M12 150H308"/>{_flin("m", " gf-vi", True)}{_flin("h", "", False)}'
    f'<text class="fe-et gf-vi" x="{_fx(0) + 6:.1f}" y="{_fy(_FA["m"]["15"][0]) - 26:.1f}">Mujeres</text><text class="fe-et" x="{_fx(0) + 6:.1f}" y="{_fy(_FA["h"]["15"][0]) + 33:.1f}">Hombres</text>'
    '<g class="gf-ex">' + ''.join(f'<text x="{_fx(i):.1f}" y="168">{t}</text>' for i, t in enumerate(('15 a 24', '25 a 44', '45 a 64', '65 o más'))) + '</g></svg></div>'
    + (f'<div class="fe-eds">{"".join(_fmi("ed", k) for k in _fk)}</div>' if _FMINI['ed'] else ''),
    _FQ + _FTE.format(81866, 'Tabla 81866'), ('Edad', 'Mujeres', 'Hombres'), [(t, _fe_p(_FA['m'][k][0]), _fe_p(_FA['h'][k][0])) for k, t in _FE[1:]],
    'Son personas distintas de cada edad, no las mismas a lo largo de los años.')
# 3. por estudios
_FES = [('basicos', 'Básicos o menos'), ('intermedios', 'Intermedios'), ('superiores', 'Superiores')]
_FG['estudios'] = _gf('estudios', 'Cuántos no hacen fuerza, según sus estudios', 'De cada 100 personas de 25 a 64 años, cuántas no hacen fuerza ningún día',
    '<ul class="gf-b fe-mb">' + ''.join(f'<li{" class=" + chr(34) + "alto" + chr(34) if i == 0 else ""}>{_fmi("es", k)}<div><span class="gf-e">{t}</span><span class="gf-v" style="--w:{_fe["estudios"][k][0]:.1f}%"><i aria-hidden="true"></i><b>{_fr(_fe["estudios"][k][0])}</b></span></div></li>' for i, (k, t) in enumerate(_FES)) + '</ul>',
    _FQ + _FTE.format(81870, 'Tabla 81870'), ('Estudios', 'Ninguno', '1 o 2', '3 o 4', '5 o 6', '7'), [(t,) + tuple(_fe_p(x) for x in _fe['estudios'][k]) for k, t in _FES])
# 4. comunidades: mapa con las fronteras oficiales (ext/mapa-ccaa.json, del IGN; pedido de Pelayo, 24/12 08:24: «un mapa más fidedigno»); el margen, aproximado, con el error que publica el INE para el sedentarismo
def _fmar(c):
    p, q = c[7] / 100, c[4] / 100; n = (1 - p) / (p * (c[8] / 100) ** 2); return 196 * (q * (1 - q) / n) ** .5
_FMED = _FA['t']['total'][0]
_FC = [(c, _fmar(c)) for c in _fe['ccaa']]
def _fcl(c, m): return 'men' if c[4] + m < _FMED else 'mas' if c[4] - m > _FMED else 'igu'
_FCL = {k: [c for c, m in _FC if _fcl(c, m) == k] for k in ('men', 'igu', 'mas')}
assert [c[1] for c in sorted(_FCL['men'], key=lambda c: c[4])] == ['Baleares', 'País Vasco', 'Navarra', 'Comunidad de Madrid', 'Cantabria'], 'repasar el texto de comunidades'
assert [c[1] for c in sorted(_FCL['mas'], key=lambda c: -c[4])] == ['Extremadura', 'Castilla y León', 'Asturias', 'Andalucía', 'Galicia', 'Castilla-La Mancha'], 'repasar el texto de comunidades'
_FMP = json.load(open('ext/mapa-ccaa.json', encoding='utf-8'))
# dónde va cada cifra: el centro de la comunidad, salvo las que tienen el centro en el borde o son muy pequeñas
_FPOS = {'GAL': (42, 47), 'AST': (96, 30), 'CTB': (150, 32), 'PVA': (192, 38), 'NAV': (219, 52), 'RIO': (193, 68), 'CYL': (124, 90), 'ARA': (247, 96), 'CAT': (308, 78), 'EXT': (86, 187), 'MAD': (163, 140), 'CLM': (192, 180),
         'VAL': (256, 186), 'BAL': (357, 187), 'AND': (128, 254), 'MUR': (229, 236), 'CAN': (300, 283), 'CEU': (109, 310), 'MEL': (184, 334)}
_FCHI = {'CEU': 'Ceuta', 'MEL': 'Melilla'}  # en el mapa son un punto: llevan un círculo para poder tocarlas y su nombre al lado (Melilla, a la izquierda: a la derecha está el recuadro de Canarias)
def _fca(c, m, s=False):
    k = c[0]; x, y = _FPOS[k]; p = _fr(c[4])
    iz = k == 'MEL'
    if k in _FCHI: fig = f'<rect class="fe-h" x="{x - (50 if iz else 14)}" y="{y - 16}" width="64" height="24"/><circle class="fe-z" cx="{x}" cy="{y - 4.5}" r="9.5"/><text class="fe-zn{" fe-iz" if iz else ""}" x="{x + (-14 if iz else 14)}" y="{y}">{_FCHI[k]}</text>'
    else: fig = f'<path class="fe-z" d="{_FMP["r"][k]["d"]}"/>'
    if k == 'BAL': fig = f'<rect class="fe-h" x="300" y="132" width="98" height="62"/>' + fig  # la cifra va debajo de Mallorca, que es más pequeña que ella
    if k == 'CAN': fig = f'<rect class="fe-h" x="{_FMP["can"][0]}" y="{_FMP["can"][1]}" width="{_FMP["can"][2]}" height="{_FMP["can"][3]}"/>{fig}<text class="fe-zn" x="{x + 13}" y="{y - .5}">Canarias</text>'
    return (f'<g class="fe-c" role="button" tabindex="0" data-t="{_fcl(c, m)}" aria-pressed="{str(s).lower()}" aria-label="{c[1]}: {p} de cada 100" data-n="{c[1]}" data-p="{p}" data-a="{_fr(c[4] - m)}" data-b="{_fr(c[4] + m)}" data-h="{_fr(c[5])}" data-m="{_fr(c[6])}">'
            f'{fig}<text class="fe-cn{" fe-fu" if k == "BAL" else ""}" x="{x}" y="{y}">{p}</text></g>')
def _fdet(c, m): return f'<b>{c[1]}: {_fr(c[4])}</b><span>de cada 100 no hacen ningún día. Con su margen, entre {_fr(c[4] - m)} y {_fr(c[4] + m)}. Mujeres, {_fr(c[6])}; hombres, {_fr(c[5])}.</span>'
_f1 = next(x for x in _FC if x[0][0] == 'MAD')
_FG['mapa'] = _gf('mapa', 'Por comunidades, con su margen de error', 'De cada 100 personas, cuántas no hacen fuerza ningún día. Toca una',
    f'<svg class="fe-mapa" viewBox="0 0 {_FMP["w"]} {_FMP["h"]}" role="group" aria-label="Mapa de España por comunidades autónomas"><rect class="fe-can" x="{_FMP["can"][0]}" y="{_FMP["can"][1]}" width="{_FMP["can"][2]}" height="{_FMP["can"][3]}" rx="7"/>'
    + ''.join(_fca(c, m, c[0] == 'MAD') for c, m in _FC) + f'<path class="fe-sel" d="{_FMP["r"]["MAD"]["d"]}"/></svg>' + f'<p class="fe-det" role="status">{_fdet(*_f1)}</p>'
    + f'<ul class="fe-ley fe-ley-m"><li data-t="men"><i aria-hidden="true"></i><span>Menos que en el conjunto de España ({_fr(_FMED)})</span></li><li data-t="igu"><i aria-hidden="true"></i><span>No se distingue</span></li><li data-t="mas"><i aria-hidden="true"></i><span>Más</span></li></ul>',
    _FQ + _FTE.format(81869, 'Tabla 81869') + '. El margen es un cálculo mío. Fronteras: © Instituto Geográfico Nacional, CC BY 4.0.', ('Comunidad', 'Ningún día', 'Margen aprox.', 'Mujeres', 'Hombres'),
    [(c[1], _fe_p(c[4]), f'{_fr(c[4] - m)} a {_fr(c[4] + m)}', _fe_p(c[6]), _fe_p(c[5])) for c, m in sorted(_FC, key=lambda x: x[0][1].replace('Á', 'A'))],
    'Dos comunidades con cifras parecidas no se pueden ordenar: la diferencia cabe en el margen.')
# 5. de 2023 a 2025
_F23 = _fe['edad2023']; _FD = [('total', 'Todas las edades')] + [(k, t + ' años' if k != '65' else '65 años o más') for k, t in _FE[1:]]
def _fd(p): return (p - 30) / 60 * 100
_FG['cambio'] = _gf('cambio', 'En 2023 eran más, en todas las edades', 'De cada 100 personas, cuántas no hacían fuerza ningún día en 2023 y en 2025',
    f'<ul class="fe-d{" con-ic" if _FMINI["ed"] else ""}">' + ''.join(f'<li>{_fmi("ed", k)}<span class="gf-e">{t}</span><span class="fe-dz" aria-hidden="true" style="--a:{_fd(_FA["t"][k][0]):.1f}%;--b:{_fd(_F23[k]):.1f}%"><i></i><em></em><u></u></span><b><span class="oculto">En 2023, </span>{_fr(_F23[k])}<span aria-hidden="true"> → </span><span class="oculto">; en 2025, </span>{_fr(_FA["t"][k][0])}</b></li>' for k, t in _FD) + '</ul>'
    '<ul class="fe-ley fe-ley-d"><li data-t="a"><i aria-hidden="true"></i><span>2023</span></li><li data-t="b"><i aria-hidden="true"></i><span>2025</span></li></ul>',
    'INE y Ministerio de Sanidad, Encuesta de Salud de España 2023 y 2025. ' + _FTE.format(72833, 'Tabla 72833') + ' y ' + _FTE.format(81866, '81866'), ('Edad', '2023', '2025'), [(t, _fe_p(_F23[k]), _fe_p(_FA['t'][k][0])) for k, t in _FD])
# 6. ejercicio en general y fuerza; 7. los tres gestos que más cuestan (antes eran frases; pedido de Pelayo, 24/12 08:07: «hacer un poco más visual la noticia»)
_FMV = [('mover', 'Algo de ejercicio', 100 - _fe['ejercicio']['total'], 100 - _fe['ejercicio']['65']), ('fuerza', 'Fuerza', 100 - _FA['t']['total'][0], 100 - _FA['t']['65'][0])]
def _fbar(e, v, c=''): return f'<span class="gf-v{c}" style="--w:{v:.1f}%"><i aria-hidden="true"></i><b>{_fr(v)}</b><small>{e}</small></span>'
_FG['mover'] = _gf('mover', 'Movernos y entrenar la fuerza', 'De cada 100 personas, cuántas lo hacen al menos un día por semana',
    '<ul class="gf-b fe-mb fe-mv">' + ''.join(f'<li>{_fmi("ej", k)}<div><span class="gf-e">{t}</span>{_fbar("de todas las edades", a, " fe-f")}{_fbar("de 65 años o más", b)}</div></li>' for k, t, a, b in _FMV) + '</ul>',
    _FQ + _FTE.format(81861, 'Tabla 81861') + ' y ' + _FTE.format(81866, '81866'), ('Qué', 'Todas las edades', '65 años o más'), [(t, _fe_p(a), _fe_p(b)) for _k, t, a, b in _FMV] + [('Diferencia', *(f'{_gf_n(_FMV[0][i] - _FMV[1][i], 1)} puntos' for i in (2, 3)))])
_FGS = [('sentarse', 'Sentarse y levantarse'), ('vestirse', 'Vestirse'), ('asearse', 'Asearse')]
_FG['gestos'] = _gf('gestos', 'Sentarse, vestirse y asearse', 'A qué parte de la gente de 55 años o más le cuesta cada gesto',
    '<ul class="fe-gs">' + ''.join(f'<li{" class=" + chr(34) + "alto" + chr(34) if i == 0 else ""}>{_fmi("ge", k, "fe-gi")}<b>{_gf_n(_fe["silla"][k], 1)} %</b><span>{t}</span></li>' for i, (k, t) in enumerate(_FGS)) + '</ul>',
    _FQ + _FTE.format(80778, 'Tabla 80778'), ('Gesto', 'Con dificultad'), [(t, _fe_p(_fe['silla'][k])) for k, t in _FGS])
# --- imágenes del artículo (opcionales) ---
_FIM = {'mancuernas': 'Dos mancuernas debajo de una cama, con polvo y una telaraña entre las dos, y unas zapatillas de casa delante', 'botas': 'Unas botas de trabajo gastadas y unas zapatillas de deporte sin estrenar, en el felpudo de casa',
        'silla': 'Una mujer mayor, de perfil, se levanta de un sillón apoyando las dos manos en los brazos'}
for _k, _t in _FIM.items():
    _i = ilus(f'fe-{_k}', 'fe-img').replace('alt=""', f'alt="{_t}"', 1); _FG['img' + _k] = f'<figure class="fe-fig">{_i}</figure>' if _i else ''
# --- las cifras del texto ---
_fT, _fH, _fM = (_FA[s]['total'][0] for s in 'thm'); _f3 = sum(_FA['t']['total'][2:]); _f1d = 100 - _fT
_FV = dict(T=_fr(_fT), T65=_fr(_FA['t']['65'][0]), H15=_fr(_FA['h']['15'][0]), M15=_fr(_FA['m']['15'][0]), H45=_fr(_FA['h']['45'][0]), M45=_fr(_FA['m']['45'][0]),
    EJ=_fr(100 - _fe['ejercicio']['total']), F1=_fr(_f1d), EJ65=_fr(100 - _fe['ejercicio']['65']), F65=_fr(100 - _FA['t']['65'][0]), EB=_fr(_fe['estudios']['basicos'][0]), ES=_fr(_fe['estudios']['superiores'][0]),
    CA=_fr(_fe['clase']['I']), CB=_fr(_fe['clase']['VI']), A23=_fr(_F23['total']), DIFL={11: 'once', 12: 'doce', 13: 'trece'}[_fr(_F23['total'] - _fT)], D3=_fr(_f3), S1=_gf_n(_fe['silla']['sentarse'], 1), S2=_gf_n(_fe['silla']['vestirse'], 1), S3=_gf_n(_fe['silla']['asearse'], 1), S1R=_fr(_fe['silla']['sentarse']))
assert all(_FA['t'][k][0] < _F23[k] for k in _FA['t']) and _fH < _F23['h'] and _fM < _F23['m'], 'ya no baja en todos: repasar «En 2023 eran 67»'
_FMD = '''En España, **{T} de cada 100 personas no entrenan la fuerza ni un solo día a la semana**. A partir de los 65 años, {T65}.

Lo dice la Encuesta de Salud de España, la que hacen el INE y el Ministerio de Sanidad. La última es de 2025, con 21.641 personas de 15 años o más. Una de las preguntas es cuántos días, en una semana normal, haces actividades «específicamente destinadas a fortalecer sus músculos».

He ido a sus tablas. Esto es lo que cuentan.

{{{{graf foto}}}}

{{{{graf imgmancuernas}}}}

## A partir de los 45, hombres y mujeres casi empatan

Entre los 15 y los 24 años la diferencia es enorme: no hacen nada de fuerza {H15} de cada 100 chicos y {M15} de cada 100 chicas. Entre los 45 y los 64 son {H45} y {M45}. El empate llega por el lado malo: a esa edad, más de la mitad de ellos y de ellas no hace nada.

{{{{graf edades}}}}

Va justo al revés de lo que nos haría falta. La fuerza llega a su máximo entre los 30 y los 39 años, y a partir de los 65 [se pierde el doble de rápido](fuerza-45.html). Es cuando menos gente la entrena.

## Movernos, nos movemos más

La encuesta también pregunta por el ejercicio en general: deporte, gimnasia, bici, caminar deprisa. De eso, {EJ} de cada 100 personas hacen algo al menos un día por semana. De fuerza, {F1}.

{{{{graf mover}}}}

Caminar está muy bien. [A partir de los 65, no basta](boletin-la-fuerza-de-tus-padres.html).

## Los estudios separan más que el sexo

Entre los 25 y los 64 años no hacen nada de fuerza {EB} de cada 100 personas con estudios básicos y {ES} de cada 100 con estudios superiores.

{{{{graf estudios}}}}

Con la clase social pasa lo mismo: del {CA} % en la más alta al {CB} % en la más baja. La encuesta no dice por qué. Pero hay un detalle que importa: pregunta por el tiempo libre. Quien se pasa ocho horas cargando cajas puede contestar que ningún día.

{{{{graf imgbotas}}}}

## Por comunidades

Baleares, País Vasco, Navarra, Madrid y Cantabria están mejor que el conjunto de España: menos gente sin entrenar la fuerza. Extremadura, Castilla y León, Asturias, Andalucía, Galicia y Castilla-La Mancha están peor. En el resto no se puede decir, porque la diferencia cabe en el margen de error.

{{{{graf mapa}}}}

No es una clasificación. Cuanta menos gente se entrevista en un sitio, más baila su cifra: en Ceuta y en Melilla, más de diez puntos arriba o abajo.

## En 2023 eran {A23}

La encuesta anterior hizo la misma pregunta, con las mismas palabras. En 2023 decían «ningún día» {A23} de cada 100 personas. En 2025, {T}. Baja en todas las edades, en hombres y en mujeres.

{{{{graf cambio}}}}

Es una buena noticia, con una pega. Bajar {DIFL} puntos en dos años es mucho. En 2025 se podía contestar por internet, por teléfono o en persona; en 2023, solo por internet o en persona. Parte del salto puede venir de ahí. Con la próxima encuesta lo sabremos mejor.

## ¿Y los dos días que pide la OMS?

La Organización Mundial de la Salud recomienda [fuerza al menos dos días por semana](actividad-oms.html). Cuánta gente llega no se puede leer en estas tablas, porque juntan a quien hace un día con quien hace dos. Lo que sí se puede decir es entre qué dos números está: **entre {D3} y {F1} de cada 100**. Los {D3} hacen tres días o más, así que llegan seguro. Los {F1} hacen al menos uno.

## Lo que más cuesta: levantarse de una silla

La misma encuesta pregunta a la gente de 55 años o más qué gestos del día a día le cuestan. El primero es sentarse y levantarse: le cuesta al {S1} %.

{{{{graf gestos}}}}

Una cifra no demuestra la otra: la encuesta no dice que a esa gente le cueste por no entrenar. Pero ese gesto es fuerza de piernas, y se entrena.

{{{{graf imgsilla}}}}

> Levantarse de la cama, del váter, del coche: todo es la misma sentadilla.

También si empiezas tarde. En 47 estudios con mayores de 50 que empezaron de cero, la fuerza subió un 29 % en prensa de pierna ([Peterson y cols., 2010](https://doi.org/10.1016/j.arr.2010.03.004)).

## Si eres de los {T}

1. **Mira de dónde partes.** Cinco levantadas de una silla y un cronómetro: el [test de la silla](test-silla.html).
2. **Empieza por dos días.** Cuatro movimientos, en el gimnasio o en casa: [Fuerza a partir de los 45](fuerza-45.html).
3. **Si es para tus padres,** [cuatro ejercicios en la cocina](boletin-la-fuerza-de-tus-padres.html), sin comprar nada.

## Lo que esta radiografía no enseña

- Es lo que cada persona dice que hace. Nadie lo ha medido.
- No pregunta qué ejercicios, con cuánto peso ni cuánto rato.
- Cuenta el tiempo libre, no la fuerza que se hace trabajando.
- Solo entra quien vive en una casa. Quien vive en una residencia no sale.'''.format(**_FV)
GRAF.update({k: v for k, v in _FG.items()})
_find = []; _fart = _art_html(_FMD, _find)
for _k in _FG: del GRAF[_k]
assert _fart.count('class="gf"') == 7 and '{{' not in _fart
# --- para la prensa: cifras, datos y cómo citarlo ---
_FCITA = 'INE y Ministerio de Sanidad, Encuesta de Salud de España 2025. Elaboración: Fuerza Basada en Evidencia.'
_FCOP = [f'En España, {_FV["T"]} de cada 100 personas de 15 años o más no entrenan la fuerza ningún día de la semana.', f'A partir de los 65 años son {_FV["T65"]} de cada 100.', f'Mujeres, {_fr(_fM)} de cada 100. Hombres, {_fr(_fH)}.',
         f'Entre los 25 y los 64 años, {_FV["EB"]} de cada 100 con estudios básicos y {_FV["ES"]} de cada 100 con estudios superiores.', f'En 2023 eran {_FV["A23"]} de cada 100.',
         f'Al {_FV["S1"]} % de las personas de 55 años o más le cuesta sentarse o levantarse.']
os.makedirs(f'{SAL}/prensa', exist_ok=True); _FCSV = 'prensa/fuerza-espana-2025.csv'
def _fc(x): return _gf_n(x, 2)
_fl = ['encuesta;grupo;sexo;ninguno;1 o 2 días;3 o 4 días;5 o 6 días;7 días;margen aproximado (puntos)']
_fl += [f'2025;{"15 años o más" if e == "total" else ne + " años"};{ns.replace("Todos", "Ambos")};' + ';'.join(_fc(x) for x in _FA[s][e]) + ';' for s, ns in _FS for e, ne in _FE]
_fl += [f'2025;25 a 64 años, estudios {t.lower()};Ambos;' + ';'.join(_fc(x) for x in _fe['estudios'][k]) + ';' for k, t in _FES]
_fl += [f'2025;{c[1]};{n};{_fc(v)};;;;;{_gf_n(m, 1) if n == "Ambos" else ""}' for c, m in _FC for n, v in (('Ambos', c[4]), ('Hombres', c[5]), ('Mujeres', c[6]))]
_fl += [f'2023;{"15 años o más" if k == "total" else dict(_FE)[k] + " años"};Ambos;{_fc(_F23[k])};;;;;' for k in ('total', '15', '25', '45', '65')] + [f'2023;15 años o más;{n};{_fc(_F23[k])};;;;;' for k, n in (('h', 'Hombres'), ('m', 'Mujeres'))]
_fl += ['', 'Porcentaje de personas según los días a la semana de actividades para fortalecer los músculos en su tiempo libre.', 'Fuente: INE y Ministerio de Sanidad. Encuesta de Salud de España 2023 y 2025 (tablas 72833; 81866; 81869 y 81870). www.ine.es', 'Elaboración: Fuerza Basada en Evidencia. fuerzabasadaenevidencia.com/fuerza-espana']
open(f'{SAL}/{_FCSV}', 'w', encoding='utf-8-sig').write('\r\n'.join(_fl) + '\r\n')
_FPNG = 'prensa/fuerza-espana-2025.png'; _FPM = 'prensa/fuerza-espana-2025-mapa.png'; _fpng = os.path.exists(_FPNG) and os.path.exists(_FPM)  # la dibuja foto-espana-imagen.mjs y se guarda en fuente/prensa/
if not _fpng: print('AVISO foto-espana: falta', _FPNG, 'o', _FPM)
_FPR = (f'<div class="fe-pr"><ul>{"".join(f"<li>{x}</li>" for x in _FCOP)}</ul><p class="fe-cita"><b>Cómo citarlo</b><span>{_FCITA}</span></p>'
    f'<p class="fe-des"><button type="button" class="btn" id="fe-co"><span aria-live="polite">Copiar las cifras</span></button>' + (f'<a href="{_FPNG}" download>La radiografía, en imagen</a><a href="{_FPM}" download>El mapa, en imagen</a>' if _fpng else '') + f'<a href="{_FCSV}" download>Los datos, en CSV</a></p></div>')
_find.append(('s-para-la-prensa', 'Si quieres usar estas cifras'))
_FTL = [(81866, 'Días de fuerza por sexo y edad, 2025'), (81870, 'Por estudios, 2025'), (81867, 'Por clase social, 2025'), (81869, 'Por comunidad autónoma, 2025'), (81861, 'Días de ejercicio en el tiempo libre, 2025'), (72833, 'Días de fuerza por sexo y edad, 2023'), (81853, 'Sedentarismo por comunidad, 2025'), (81959, 'Error de muestreo del sedentarismo, 2025')]
_FFU = ('<details class="f45-fu fe-fu" id="fuentes"><summary>De dónde sale cada número</summary><ol class="f45-fl">' + ''.join(f'<li>{t}. INE, {_FTE.format(n, f"tabla {n}")}.</li>' for n, t in _FTL)
    + f'<li>Sentarse, vestirse y asearse a partir de los 55: INE, {_FTE.format(80778, "tabla 80778")}, y <a href="https://www.ine.es/dyngs/Prensa/ESdE2025.pdf" rel="noopener">nota de prensa del 20 de octubre de 2026</a>. Cuenta quien tiene alguna dificultad, mucha o no puede.</li>'
    '<li>Personas entrevistadas y fechas: <a href="https://www.sanidad.gob.es/estadEstudios/estadisticas/encuestaSaludEspana/ESdE_2025/ESdE2025_Nota_Tecnica.pdf" rel="noopener">nota técnica del Ministerio de Sanidad</a>. Las entrevistas se hicieron entre abril de 2025 y marzo de 2026. Las de 2023, <a href="https://www.sanidad.gob.es/gabinete/notasPrensa.do?id=6680" rel="noopener">entre agosto de 2023 y agosto de 2024, en persona y por internet</a>.</li>'
    '<li>La pregunta: O9 del cuestionario de adultos, igual en <a href="https://www.sanidad.gob.es/estadEstudios/estadisticas/encuestaSaludEspana/ESdE_2025/esde25_cues_a.pdf" rel="noopener">2025</a> y en <a href="https://ine.es/metodologia/t15/esde23_cues_a.pdf" rel="noopener">2023</a>.</li>'
    f'<li>Fuerza dos días por semana: Bull FC y cols. World Health Organization 2020 guidelines on physical activity and sedentary behaviour. Br J Sports Med. 2020;54(24):1451-62. {_gf_doi("10.1136/bjsports-2020-102955", "doi:10.1136/bjsports-2020-102955")}</li>'
    f'<li>Máximo de fuerza y pérdida desde los 65: Tomkinson GR y cols. J Sport Health Sci. 2024. {_gf_doi("10.1016/j.jshs.2024.101014", "doi:10.1016/j.jshs.2024.101014")}</li>'
    f'<li>Empezar de cero después de los 50: Peterson MD y cols. Ageing Res Rev. 2010;9(3):226-37. {_gf_doi("10.1016/j.arr.2010.03.004", "doi:10.1016/j.arr.2010.03.004")}</li></ol>'
    '<p class="fe-met"><b>El margen de cada comunidad es un cálculo mío.</b> El INE no publica el error de la pregunta de fuerza, pero sí el del sedentarismo, que sale de las mismas entrevistas. Con ese error se deduce el tamaño efectivo de la muestra de cada comunidad y, con él, un margen aproximado del 95 %. Las cifras del texto van redondeadas; las exactas están en «Los números» de cada gráfica. Tablas leídas el 24 de diciembre de 2026.</p></details>')
FE_JS = r'''<script>(function(){var f=document.getElementById('graf-foto'),D=JSON.parse(f.querySelector('.fe-dat').textContent),v={s:'t',e:'total'},L=f.querySelectorAll('.fe-ley b'),C=f.querySelectorAll('.fe-cien use');
var Q={t:'',m:'mujeres',h:'hombres'},E={total:'','15':'de 15 a 24 años','25':'de 25 a 44 años','45':'de 45 a 64 años','65':'de 65 años o más'};
function pinta(){var r=D[v.s][v.e],i=0;[3,2,1,0].forEach(function(k){for(var n=0;n<r[k];n++)C[i++].setAttribute('data-k',k)});[].forEach.call(L,function(b,k){b.textContent=r[k]});
var q=[Q[v.s]||(E[v.e]?'personas':''),E[v.e]].filter(Boolean).join(' ');f.querySelector('.gf-r').innerHTML='<b>'+r[0]+'</b> de cada 100 '+(q?q+' ':'')+'no hacen fuerza ningún día'}
[].forEach.call(f.querySelectorAll('.gf-op'),function(g){var B=[].slice.call(g.querySelectorAll('button'));B.forEach(function(b){b.addEventListener('click',function(){B.forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});v[g.dataset.op]=b.dataset.v;pinta()})})});
var M=document.getElementById('graf-mapa'),T=[].slice.call(M.querySelectorAll('.fe-c')),d=M.querySelector('.fe-det'),S=M.querySelector('.fe-sel');T.forEach(function(b){function va(){T.forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});var x=b.dataset,z=b.querySelector('.fe-z');
S.setAttribute('d',z.getAttribute('d')||'M'+(z.getAttribute('cx')-9.5)+' '+z.getAttribute('cy')+'a9.5 9.5 0 1 0 19 0a9.5 9.5 0 1 0 -19 0');
d.innerHTML='<b>'+x.n+': '+x.p+'</b><span>de cada 100 no hacen ningún día. Con su margen, entre '+x.a+' y '+x.b+'. Mujeres, '+x.m+'; hombres, '+x.h+'.</span>'}
b.addEventListener('click',va);b.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();va()}})});
var c=document.getElementById('fe-co');c.addEventListener('click',function(){var s=c.querySelector('span'),o=s.textContent,t=[].map.call(document.querySelectorAll('.fe-pr li'),function(x){return x.textContent}).join('\n')+'\nFuente: '+document.querySelector('.fe-cita span').textContent+' fuerzabasadaenevidencia.com/fuerza-espana';
function ya(x){s.textContent=x;setTimeout(function(){s.textContent=o},2200)}if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(function(){ya('Copiadas')},function(){ya('Selecciónalas y cópialas')});else ya('Selecciónalas y cópialas')})})();</script>'''
_FREL = [('test-silla.html', 'Test de la silla'), ('fuerza-45.html', 'Fuerza a partir de los 45'), ('chequeo.html', 'Chequeo de 10 minutos'), ('actividad-oms.html', '¿Llegas a lo que pide la OMS?')]
_fcu = f'''<section class="art-s"><div class="in art-in">
<article class="art prosa fe">
{_fart}
<h2 id="s-para-la-prensa">Si quieres usar estas cifras<a class="art-ancla" href="#s-para-la-prensa" aria-label="Enlace a esta sección">#</a></h2>
<p>Las cifras y las gráficas se pueden usar citando la fuente. Si eres periodista y quieres que te las explique, en <a href="prensa.html">Para la prensa</a> tienes cómo localizarme.</p>
{_FPR}
<p class="art-firma">{RUBRICA}</p>
{_FFU}
</article>
<div class="art-lado"><nav class="art-indice sube" aria-label="En este artículo"><p class="art-rel-t">En este artículo</p><ol>{"".join(f'<li><a href="#{i_}">{t}</a></li>' for i_, t in _find)}</ol></nav>
<div class="art-rel sube"><p class="art-rel-t">Pruébalo tú</p><ul>{"".join(f'<li><a href="{u}">{t}</a></li>' for u, t in _FREL)}</ul></div></div>
</div></section>{ART_IND_JS}
{_bc_bloque(next(t for t in TEMAS if t["id"] == "envejecer"))}{GRAF_JS}{FE_JS}'''
SEC_SIG[FE] = (('aprende.html', 'Aprende'), ('fuerza-45.html', 'Fuerza a partir de los 45'))
_FDES = f'{_FV["T"]} de cada 100 personas no entrenan la fuerza ningún día. Los datos oficiales de 2025, por edad, sexo, estudios y comunidad autónoma.'
pagina(FE, 'Radiografía de la fuerza en España', _FDES, 'Radiografía de la fuerza en España.', 'Cuánta gente la entrena y quién la entrena menos. Los datos oficiales, en siete gráficas.', _fcu, padre=('aprende.html', 'Aprende'))
FECHAS[FE] = '2026-12-24'
_h = open(f'{SAL}/{FE}', encoding='utf-8').read()
if 'class="marca-agua"' in _h: _h = re.sub(r'<div class="marca-agua">.*?</svg></div>', ilus('art-banco-fuerza-3'), _h, count=1, flags=re.S)  # provisional, hasta que llegue web-fuerza-espana
_m = re.search(r'(<header class="hero mini[^>]*>.*?<p class="sub">.*?</p>)', _h, re.S); _ff = FECHAS[FE]
_h = _h[:_m.end()] + firma(FE, '#fuentes').replace('Actualizado el', 'Publicado el').replace(f'title="Comprobadas en PubMed el {fecha_es(_FU["comprobado"])}">Fuentes comprobadas', '>Fuentes') + _h[_m.end():]
_ld = [{'@context': 'https://schema.org', '@type': 'Article', 'headline': 'Radiografía de la fuerza en España', 'description': _FDES, 'url': WEB + FE, 'mainEntityOfPage': WEB + FE, 'datePublished': _ff, 'dateModified': _ff, 'inLanguage': 'es', 'author': PERSONA,
        'image': f'{WEB}og/fuerza-espana.jpg', 'publisher': {'@type': 'Organization', 'name': 'Fuerza Basada en Evidencia', 'url': WEB, 'logo': {'@type': 'ImageObject', 'url': WEB + 'icono-512.png'}}},
       {'@context': 'https://schema.org', '@type': 'Dataset', 'name': 'Entrenamiento de fuerza en España, 2025', 'description': 'Porcentaje de personas de 15 años o más según los días a la semana que dedican a actividades para fortalecer los músculos en su tiempo libre, por sexo, edad, estudios y comunidad autónoma. Elaborado con las tablas de la Encuesta de Salud de España (INE y Ministerio de Sanidad).',
        'url': WEB + FE, 'inLanguage': 'es', 'temporalCoverage': '2025-04/2026-03', 'spatialCoverage': 'España', 'creator': {'@type': 'Organization', 'name': 'Fuerza Basada en Evidencia', 'url': WEB}, 'isBasedOn': 'https://www.ine.es/jaxi/Tabla.htm?tpx=81866&L=0', 'isAccessibleForFree': True,
        'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'text/csv', 'contentUrl': WEB + _FCSV}]}]
_h = _h.replace('</head>', ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in _ld) + '</head>', 1)
_a = f'<meta property="og:image" content="{WEB}og.png">'; assert _h.count(_a) == 1
open(f'{SAL}/{FE}', 'w', encoding='utf-8').write(_h.replace(_a, f'<meta property="og:image" content="{WEB}og/fuerza-espana.jpg">'))
_ol = [x for x in json.load(open(_olf, encoding='utf-8')) if x['f'] != 'og/fuerza-espana.jpg'] + [{'f': 'og/fuerza-espana.jpg', 't': 'Radiografía de la fuerza en España', 's': f'{_FV["T"]} de cada 100 personas no la entrenan ningún día.', 'e': '', 'i': 'fe-compartir' if os.path.exists('web-img/fe-compartir.webp') else 'art-banco-fuerza-3'  # la misma radiografía, más a la derecha, para que el título no la pise
    }]
open(_olf, 'w', encoding='utf-8').write(json.dumps(_ol, ensure_ascii=False))
_ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8'))
_ix.append({'t': 'Radiografía de la fuerza en España', 'u': FE, 'd': _FDES, 'k': 'españa españoles encuesta salud ine datos cifras estadistica cuanta gente entrena fuerza comunidades autonomas edad mujeres hombres mapa informe prensa', 'y': 'Artículo'})
open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':')))
SEC_PAGS += [FE]
# --- desde dónde se llega ---
_fen = f'<a href="{FE}">Radiografía de la fuerza en España</a>'
_parchea('prensa.html', '<ul class="prn-t sube">', f'<ul class="prn-t sube"><li>{_fen}</li>')
_parchea('tema-envejecer.html', f'<b>Si aún no llegas a los 60</b>{_4en}</p>', f'<b>Si aún no llegas a los 60</b>{_4en}<b>Los datos</b>{_fen}</p>')
_parchea(F45, '<p class="f45-fr">', f'<p class="f45-dato">Entre los 45 y los 64 años, {_fr(_FA["t"]["45"][0])} de cada 100 personas no hacen fuerza ningún día. {_fen}.</p>\n    <p class="f45-fr">')
for _a in ('boletin-fuerza-por-edad.html', 'boletin-la-fuerza-de-tus-padres.html'): _parchea(_a, '<p class="art-rel-t">Pruébalo tú</p><ul>', f'<p class="art-rel-t">Pruébalo tú</p><ul><li>{_fen}</li>')
print('foto de la fuerza: lista ·', _FV['T'], 'de cada 100')
