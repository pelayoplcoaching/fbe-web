# Para los buscadores con inteligencia artificial (22/12/2026): llms.txt (índice de la web en texto) y llms-full.txt (lo que digo, con sus fuentes).
# Es un resumen de lo que ya está publicado: nada nuevo. Lo ejecuta interior.py al final del todo. No entran las páginas ocultas (Esencial) ni las de datos de cada persona.
def _ia_t(h): return re.sub(r'\s+', ' ', _html.unescape(re.sub(r'<[^>]+>', '', h))).strip()
def _ia_l(u, t, d): return f'- [{t}]({WEB}{u}): {d}'
_IA_CAB = ['# Fuerza Basada en Evidencia', '',
 '> Web de Pelayo Fernández Cidón, médico especialista en Medicina Interna (colegiado n.º ' + COLEGIADO + ', ' + COLEGIO + ') y entrenador. Fuerza, nutrición y salud explicadas con sus estudios, en español de España. Herramientas gratuitas, artículos, preguntas y asesoría.', '',
 'Cómo citarlo: «Pelayo Fernández Cidón, Fuerza Basada en Evidencia» y el enlace a la página. Es información general y no sustituye a una consulta médica.',
 f'Canal de YouTube: https://www.youtube.com/@FuerzaBasadaEnEvidencia · Texto completo: {WEB}llms-full.txt · Mapa del sitio: {WEB}sitemap.xml', '']
_ia = list(_IA_CAB)
_ia += ['## Quién escribe y con qué método', _ia_l('quien-soy.html', 'Quién soy', 'formación, trayectoria y forma de trabajar.'), _ia_l('evidencia.html', 'Cómo trabajo la evidencia', 'qué estudios elijo, cómo los compruebo y qué no es esta web.'),
        _ia_l('mapa-evidencia.html', 'Mapa de la evidencia', f'los {len(MAPA)} estudios que cito, con qué preguntaron, qué salió y su letra pequeña.'), _ia_l('fuentes.html', 'Fuentes', 'de dónde sale cada cifra de las herramientas.'), '']
_ia += ['## Herramientas gratuitas'] + [_ia_l(u, t, d) for u, _s, _i, t, d in HERR_MAS] + ['']
for _i, _t, _l in _PR_G:
    if _l: _ia += [f'## Preguntas: {_t}'] + [_ia_l(p['arch'], p['p'], p['c']) for p in _l] + ['']
_ia += ['## Mitos, con su veredicto'] + [_ia_l(f'mitos.html#{m[0]}', m[2], f'{m[4] or MITO_VER[m[3]]}. {_ia_t(m[6])}') for m in MITOS] + ['']
_ia += ['## Artículos'] + [_ia_l(a['arch'], a.get('corto') or a['titulo'], a['desc']) for a in sorted(ART, key=lambda x: x['fecha'], reverse=True)] + ['']
_ia += ['## Guías gratuitas en PDF', _ia_l('guias-gratis.html', 'Guías gratuitas', f'las {GG_N}, por temas, para pedirlas por correo.'), '']
_ia += ['## Asesoría', _ia_l('programas.html', 'Programas', 'los programas de asesoría y qué incluye cada uno.'), _ia_l('puesta-a-punto.html', 'Puesta a punto', 'una consulta única con plan.'), _ia_l('dudas.html', 'Dudas', 'cómo funciona la asesoría.'), '']
open(f'{SAL}/llms.txt', 'w', encoding='utf-8').write('\n'.join(_ia))
_if = list(_IA_CAB) + ['# Preguntas y respuestas', '']
for p in PREG:
    _if += [f'## {p["p"]}', f'{WEB}{p["arch"]}', '', f'**{p["c"]}**', ''] + sum(([x, ''] for x in p['r']), []) + ([f'Ojo: {p["l"]}', ''] if p['l'] else []) + ([f'Estudios: ' + '; '.join(f'{c} ({_pr_doi(d)})' for d, c in p['f']), ''] if p['f'] else [])
_if += ['# Los estudios, uno a uno', '']
for e in MAPA: _if += [f'- {e["preg"]} {e["res"]} Ojo: {e["ojo"]} ({e["q"]}, {e["url"]})']
_if += ['', '# Lo esencial de cada vídeo', '']
for v in VIDS:
    if EN_MIN.get(v['id']): _if += [f'## {v["t"]} ({v["f"]})', f'https://www.youtube.com/watch?v={v["id"]}'] + [f'- {m} {x}' for _s, m, x in EN_MIN[v['id']]] + ['']
_if += ['# Glosario', ''] + [f'- {g[1]}: {g[3]}' for g in GLOS]
open(f'{SAL}/llms-full.txt', 'w', encoding='utf-8').write('\n'.join(_if) + '\n')
assert not re.search(r'FBE Esencial|esencial\.html', '\n'.join(_ia + _if)), 'ia: Esencial sigue oculta hasta el 3/1'
print('llms.txt:', len(_ia), 'líneas; llms-full.txt:', round(len('\n'.join(_if)) / 1000), 'mil caracteres')
