# ===== Las 10 buenas noticias de 2026 (24/12/2026): buenas-noticias-2026.html y diez paginas noticia-<slug>.html =====
# Encargo de Pelayo (24/12, 08:50): rescatar el carrusel del 23/12 y hacer «una página web a modo de noticia con cada una de ellas».
# Los textos estan en noticias/NN-<slug>.md: cabecera entre ---, y el cuerpo con el mismo markdown que los articulos (_art_html). Las cifras se comprobaron el
# 24/12/2026 en PubMed, el INE, el Ministerio de Sanidad, el de Deportes y la OCDE; cada pagina lleva su fuente.
# Reglas del texto: una asociacion se dice asociacion, siempre hay «La letra pequeña», y nada de cambiar medicacion por cuenta propia.
# Imagenes propias: entran solas si existen en web-img/: no-cab-NN (cabecera y compartir), no-esc-NN (escena dentro del texto), web-buenas-noticias-2026 (la portada).
# Las miniaturas de arcilla del carrusel (no-mini-NN) van en las tarjetas. Prompts: doc «claude/buenas-noticias-web-imagenes-prompts.md».
# Lo ejecuta interior.py despues de foto_espana.py. Estilos al final de equi.css («LAS BUENAS NOTICIAS»), prefijo no-. Prueba: pruebas/noticias.mjs.
import glob as _ng
NOH = 'buenas-noticias-2026.html'; _NOF = '2026-12-24'
def _no_lee(p):
    _, cab, cuerpo = open(p, encoding='utf-8').read().split('---', 2); m = {}
    for l in cab.strip().splitlines(): k, v = l.split(':', 1); m[k.strip()] = v.strip()
    m['n'] = int(os.path.basename(p)[:2]); m['nn'] = f"{m['n']:02d}"; m['arch'] = f"noticia-{m['slug']}.html"; m['cuerpo'] = cuerpo.strip()
    m['rel'] = [x.strip() for x in m['rel'].split(',')]; m['ficha'] = [tuple(y.strip() for y in x.split('=', 1)) for x in m['ficha'].split('|')]
    return m
NOT = [_no_lee(p) for p in sorted(_ng.glob('noticias/*.md'))]; assert [x['n'] for x in NOT] == list(range(1, 11))
# --- paneles: botones que cambian lo que se ve (sin JavaScript queda el primero y los numeros estan en «Los numeros») ---
def _no_pan(et, L):
    return (f'<div class="gf-op" role="group" aria-label="{et}">' + ''.join(f'<button type="button" data-v="{i}" aria-pressed="{str(i == 0).lower()}">{t}</button>' for i, (t, _) in enumerate(L)) + '</div>'
            + ''.join(f'<div class="no-pan" data-p="{i}"{"" if i == 0 else " hidden"}>{h}</div>' for i, (_, h) in enumerate(L)))
def _no_men(x): return f'{x} % menos'
_NG = {}
# 1. cinco minutos (Ekelund 2026)
_NG['minutos'] = _gf('minutos', 'Cuántas muertes podrían evitarse', 'Con un cambio pequeño, según quién lo haga',
    _no_pan('Quién cambia', [('Casi todos', _gf_barras([('5 minutos más al día', 10, _no_men(10)), ('Media hora menos de silla', 7.3, _no_men(7))], 12, alto=(0,))),
                             ('Solo quien menos se mueve', _gf_barras([('5 minutos más al día', 6, _no_men(6)), ('Media hora menos de silla', 3, _no_men(3))], 12, alto=(0,)))]),
    '40.327 personas. ' + _gf_doi('10.1016/S0140-6736%2825%2902219-6', 'Ekelund y cols., 2026'), ('Cambio', 'Casi todos', 'Solo quien menos se mueve'),
    [('5 minutos más al día', '10,0 % (6,3 a 13,4)', '6,0 % (4,3 a 7,4)'), ('Media hora menos de silla', '7,3 % (4,8 a 9,6)', '3,0 % (2,0 a 4,1)')],
    '«Casi todos» son todos menos el 20 % que ya se mueve más. Entre paréntesis, el margen de error.')
# 2. la guia (Currier 2026)
_ngu = [('Fuerza', ['Pesos altos: desde el 80 % de tu máximo', 'Dos o tres series por ejercicio', 'El recorrido completo', 'Al principio de la sesión', 'Dos días por semana o más']),
        ('Músculo', ['Diez series o más a la semana para cada músculo', 'Cargar más la bajada que la subida']),
        ('Potencia', ['Pesos medios: del 30 al 70 % de tu máximo', 'Pocas repeticiones', 'Subir rápido, con intención'])]
_ngn = ['Llegar al fallo', 'Máquinas o peso libre', 'Ejercicios más complicados', 'Los segundos de cada repetición', 'La periodización']
_NG['guia'] = _gf('guia', 'Qué ayuda, según lo que busques', 'Elige tu objetivo',
    _no_pan('Tu objetivo', [(t, '<ul class="no-si">' + ''.join(f'<li>{x}</li>' for x in l) + '</ul>') for t, l in _ngu])
    + '<p class="no-tt">Lo que no cambió el resultado de forma consistente</p><ul class="no-no">' + ''.join(f'<li>{x}</li>' for x in _ngn) + '</ul>',
    '137 revisiones. ' + _gf_doi('10.1249/MSS.0000000000003897', 'Currier y cols., 2026'), ('Objetivo', 'Lo que ayuda'), [(t, '; '.join(l)) for t, l in _ngu])
# 3. la dosis (Zhang 2026, tablas 2 y 3): puntos con su margen
_nd = [('0', 1, 1, 1), ('1 a 29', .95, .92, .97), ('30 a 59', .91, .87, .95), ('60 a 89', .91, .86, .96), ('90 a 119', .87, .81, .95), ('120 o más', .92, .86, .98)]
def _ndx(i): return 48 + i * 50.5
def _ndy(r): return 18 + (1.02 - r) / .24 * 126
_NG['dosis'] = _gf('dosis', 'El punto más bajo, entre 90 y 119 minutos', 'Riesgo de morir según los minutos de fuerza a la semana. Quien no hace nada es el 100 %',
    '<div class="gf-c"><svg viewBox="0 0 320 178" aria-hidden="true">' + ''.join(f'<path class="gf-g" d="M34 {_ndy(v):.1f}H312"/>' for v in (.9, .8)) + f'<path class="gf-eje" d="M34 {_ndy(1):.1f}H312"/><g class="gf-ej">' + ''.join(f'<text x="29" y="{_ndy(v) + 3.5:.1f}">{round(v * 100)} %</text>' for v in (1, .9, .8)) + '</g>'
    f'<path class="gf-l no-hilo" d="M{" L".join(f"{_ndx(i):.1f} {_ndy(r):.1f}" for i, (_, r, _a, _b) in enumerate(_nd))}"/>'
    + ''.join((f'<path class="no-mar" d="M{_ndx(i):.1f} {_ndy(a):.1f}V{_ndy(b):.1f}"/>' if a != b else '') + f'<circle class="gf-pt{" no-oro" if i == 4 else ""}" cx="{_ndx(i):.1f}" cy="{_ndy(r):.1f}" r="{7 if i == 4 else 5}"/>' for i, (_, r, a, b) in enumerate(_nd))
    + '<g class="gf-ex">' + ''.join(f'<text x="{_ndx(i):.1f}" y="160">{e.replace(" a ", "-").replace("120 o más", "120+")}</text>' for i, (e, *_) in enumerate(_nd)) + '<text x="173" y="174">minutos de fuerza a la semana</text></g></svg></div>'
    '<p class="gf-r"><b>13 %</b> menos de riesgo, con 90 a 119 minutos</p>',
    '147.374 personas. ' + _gf_doi('10.1136/bjsports-2025-110503', 'Zhang y cols., 2026'), ('Minutos a la semana', 'Riesgo', 'Margen (95 %)'), [(e, f'{round(r * 100)} %', 'referencia' if a == b else f'{round(a * 100)} a {round(b * 100)} %') for e, r, a, b in _nd],
    'Es una asociación. Ya descuenta el ejercicio aeróbico que hacía cada uno.')
_nj = [('Solo fuerza, de una a dos horas', 11, '0,89 (0,76 a 1,05)'), ('Solo aeróbico, lo mínimo de la OMS', 26, '0,74 (0,72 a 0,77)'), ('Las dos cosas', 30, '0,70 (0,63 a 0,79)'), ('Mucho aeróbico y la misma fuerza', 45, '0,55 (0,50 a 0,60)')]
_NG['junto'] = _gf('junto', 'La fuerza, el aeróbico y las dos cosas', 'Cuánto menos riesgo de morir que quien apenas hace nada',
    _gf_barras([(e, v, _no_men(v)) for e, v, _ in _nj], 55, alto=(2, 3)),
    '147.374 personas. ' + _gf_doi('10.1136/bjsports-2025-110503', 'Zhang y cols., 2026'), ('Qué hacía', 'Menos riesgo', 'Cociente y margen (95 %)'), [(e, f'{v} %', t) for e, v, t in _nj],
    'Lo mínimo de la OMS son dos horas y media a la semana a paso ligero. En «solo fuerza», el margen de error incluye que no haya diferencia.')
# 4. depresion (Clegg 2026): diferencias estandarizadas con su margen
_na = [('Frente a no hacer nada', -.67, -.82, -.52, 'Menos síntomas'), ('Lo mismo, solo con los ensayos mejor hechos', -.46, -.88, -.04, 'Menos síntomas'), ('Frente a la terapia psicológica', .03, -.16, .23, 'Sin diferencia clara'), ('Frente a los antidepresivos', -.11, -.33, .10, 'Sin diferencia clara')]
def _nax(v): return (v + 1) / 1.35 * 100
_NG['animo'] = _gf('animo', 'El ejercicio, comparado con lo demás', 'A la izquierda de la línea, menos síntomas con el ejercicio. La raya es el margen de error',
    f'<ul class="no-i" style="--o:{_nax(0):.1f}%">' + ''.join(f'<li{" class=" + chr(34) + "alto" + chr(34) if b < 0 else ""}><span class="gf-e">{e}</span><b>{t}</b><span class="no-z" aria-hidden="true"><i style="--a:{_nax(a):.1f}%;--b:{_nax(b):.1f}%"></i><em style="--x:{_nax(m):.1f}%"></em></span></li>' for e, m, a, b, t in _na) + '</ul>',
    '73 ensayos. ' + _gf_doi('10.1002/14651858.CD004366.pub7', 'Clegg y cols., Cochrane 2026'), ('Comparación', 'Diferencia (SMD)', 'Margen (95 %)', 'Ensayos'),
    [(e, _gf_n(m, 2), f'{_gf_n(a, 2)} a {_gf_n(b, 2)}', n) for (e, m, a, b, _), n in zip(_na, (57, 7, 10, 5))],
    'Cuando la raya toca la línea, no se puede decir que haya diferencia. La certeza es baja frente a no hacer nada y frente a los antidepresivos, y moderada frente a la terapia.')
# 5. tension (Yuan 2026)
_nt = [('Acuático', 10.3, 21), ('Plataforma vibratoria', 9.5, 9), ('Bicicleta', 8.2, 40), ('Mente-cuerpo', 7.8, 17), ('Isométrico', 7.4, 27), ('Aeróbico', 6.1, 91), ('Fuerza y aeróbico', 5.8, 52), ('Fuerza', 5.6, 72), ('Intervalos (HIIT)', 4.5, 39), ('Caminar', 3.7, 55)]
_NG['diez'] = _gf('diez', 'Cuánto baja la tensión alta con cada ejercicio', 'Milímetros de mercurio, de media, frente a no hacer ejercicio. Entre paréntesis, cuántos ensayos hay de cada uno',
    _gf_barras([(f'{e} ({n})', -v, None) for e, v, n in _nt], 12, d=1, alto=(5, 7)),
    '284 ensayos, 18.750 personas. ' + _gf_doi('10.1016/j.maturitas.2026.109132', 'Yuan y cols., 2026'), ('Ejercicio', 'Baja la alta', 'Ensayos'), [(e, _gf_n(-v, 1), n) for e, v, n in _nt], 'Marcados, los dos más estudiados. El orden es poco fiable.')
# 6. tirzepatida (Green 2026)
_nf = [('Press de banca', -4.09, 4.68), ('Jalón al pecho', -4.42, 8.58), ('Extensión de rodilla', -4.42, 5.88)]
def _nfb(v, t): return f'<span class="no-db {"no-mas" if v > 0 else "no-menos"}" style="--w:{abs(v) / 9 * 100:.1f}%"><i aria-hidden="true"></i><b><span class="oculto">{t}: </span>{"+" if v > 0 else ""}{_gf_n(v, 1)} kg</b></span>'
_NG['farmaco'] = _gf('farmaco', 'La fuerza, a las 40 semanas', 'Kilos que levantan de más o de menos, frente al principio',
    '<ul class="no-dv">' + ''.join(f'<li><span class="gf-e">{e}</span>{_nfb(a, "Solo el fármaco")}{_nfb(b, "Fármaco y fuerza")}</li>' for e, a, b in _nf) + '</ul><ul class="no-ley"><li data-t="a"><i aria-hidden="true"></i>Solo el fármaco</li><li data-t="b"><i aria-hidden="true"></i>Fármaco y fuerza</li></ul>',
    '120 personas. ' + _gf_doi('10.1038/s41591-026-04752-5', 'Green y cols., 2026'), ('Qué', 'Solo el fármaco', 'Fármaco y fuerza'), [(e, _gf_n(a, 2) + ' kg', '+' + _gf_n(b, 2) + ' kg') for e, a, b in _nf] + [('Peso', '\u221222,61 kg', '\u221222,28 kg'), ('Grasa', '\u221217,19 kg', '\u221217,98 kg'), ('Masa magra', '\u22124,67 kg', '\u22123,57 kg')],
    'El peso perdido fue el mismo en los dos grupos.')
# 7. mayores fragiles (Benali 2026)
_nm = [('Muy ligero (25-35 %)', 27.6, '20,9 a 34,4'), ('Ligero (40-50 %)', 23.6, '19,8 a 27,4'), ('Medio (55-65 %)', 28.3, '23,3 a 33,3'), ('Alto (70-80 %)', 19.9, '15,7 a 24,1')]
_NG['fragiles'] = _gf('fragiles', 'Kilos ganados en la prensa de piernas', 'Según el peso con el que les tocó entrenar, en doce semanas',
    _gf_barras([(e, v, f'+{_gf_n(v, 1)} kg') for e, v, _ in _nm], 34, alto=(0, 1, 2, 3)),
    '234 personas. ' + _gf_doi('10.1002/jcsm.70445', 'Benali y cols., 2026'), ('Peso de entrenamiento', 'Ganancia', 'Margen (95 %)'), [(e, f'+{_gf_n(v, 1)} kg', m) for e, v, m in _nm], 'El porcentaje es del máximo que cada uno podía mover una vez.')
# 8. un poco de todo (Koemel 2026)
_np = [('Un poco mejor en las tres', 10, '0,90 (0,88 a 0,94)'), ('En la mitad de la tabla', 41, '0,59 (0,49 a 0,70)'), ('Casi todo bien', 57, '0,43 (0,30 a 0,62)')]
_NG['poco'] = _gf('poco', 'Infartos, ictus e insuficiencia cardiaca', 'Cuánto menos riesgo que el grupo que peor dormía, menos se movía y peor comía',
    '<ul class="no-tres"><li><b>+11 min</b><span>de sueño</span></li><li><b>+4,5 min</b><span>de ejercicio que cueste</span></li><li><b>+3</b><span>puntos de dieta</span></li></ul>' + _gf_barras([(e, v, _no_men(v)) for e, v, _ in _np], 70, alto=(0,)),
    '53.242 personas. ' + _gf_doi('10.1093/eurjpc/zwag141', 'Koemel y cols., 2026'), ('Grupo', 'Menos riesgo', 'Cociente y margen (95 %)'), [(e, f'{v} %', t) for e, v, t in _np], '«Casi todo bien» es dormir de 8 a 9,4 horas, moverse de 42 a 104 minutos al día y comer como el mejor tercio.')
# 9. España (EHD 2024/25, cuadro resumen)
_ne = {'año': ((65.5, 63.1, 66.2), (53.9, 51.8, 59.5), (59.6, 57.3, 62.7)), 'semana': ((59.6, 57.5, 56.3), (50.2, 47.7, 51.7), (54.8, 52.5, 53.9))}
def _nex(i): return 40 + i * 118
def _ney(p): return 148 - (p - 44) / 26 * 128
def _nel(k):
    h, m, _t = _ne[k]
    def lin(V, c, dy): return f'<path class="gf-l{c}" d="M{" L".join(f"{_nex(i)} {_ney(v):.1f}" for i, v in enumerate(V))}"/>' + ''.join(f'<circle class="gf-pt{c}" cx="{_nex(i)}" cy="{_ney(v):.1f}" r="5"/><text class="gf-m{c}" x="{_nex(i)}" y="{_ney(v) + dy:.1f}" text-anchor="middle">{_gf_n(v, 1)}</text>' for i, v in enumerate(V))
    return (f'<div class="gf-c"><svg viewBox="0 0 320 182" aria-hidden="true"><path class="gf-eje" d="M22 158H298"/>{lin(h, " gf-vi", -11)}{lin(m, "", 18)}'
            '<g class="gf-ex">' + ''.join(f'<text x="{_nex(i)}" y="174">{a}</text>' for i, a in enumerate(('2020', '2022', '2024-25'))) + f'</g></svg></div><p class="gf-r">Distancia en 2024-25: <b>{_gf_n(h[2] - m[2], 1)}</b> puntos. En 2022, {_gf_n(h[1] - m[1], 1)}</p>')
_NG['deporte'] = _gf('deporte', 'Quién hace deporte en España', 'De cada 100 personas de 15 años o más',
    '<ul class="no-ley no-ley-l"><li data-t="b"><i aria-hidden="true"></i>Mujeres</li><li data-t="a"><i aria-hidden="true"></i>Hombres</li></ul>' + _no_pan('Con qué frecuencia', [('En el último año', _nel('año')), ('Todas las semanas', _nel('semana'))]),
    'Ministerio de Educación, Formación Profesional y Deportes. <a href="https://www.educacionfpydeportes.gob.es/dam/jcr:611ae335-b5ac-466f-9bc3-aee89f3a071b/ehd-2024-25-cuadro-resumen.pdf" rel="noopener">Encuesta de Hábitos Deportivos 2024/25</a>', ('Quién', '2020', '2022', '2024-25'),
    [(f'{q}, {t}',) + tuple(_gf_n(v, 1) + ' %' for v in _ne[k][i]) for k, t in (('año', 'en el año'), ('semana', 'cada semana')) for q, i in (('Todos', 2), ('Hombres', 0), ('Mujeres', 1))])
# 10. esperanza de vida (INE, serie 2015-2025)
_nv = {'Todos': (82.67, 83.08, 83.05, 83.15, 83.53, 82.28, 83.03, 83.08, 83.77, 84.01, 84.05), 'Mujeres': (85.39, 85.82, 85.71, 85.83, 86.19, 85.04, 85.81, 85.74, 86.34, 86.53, 86.53), 'Hombres': (79.89, 80.26, 80.32, 80.40, 80.78, 79.52, 80.20, 80.36, 81.11, 81.38, 81.47)}
def _nvx(i): return 26 + i * 26.8
def _nvl(q):
    V = _nv[q]; lo = min(V) - .35; hi = max(V) + .35
    def y(v): return 134 - (v - lo) / (hi - lo) * 116
    return ('<div class="gf-c"><svg viewBox="0 0 320 162" aria-hidden="true"><path class="gf-eje" d="M14 138H306"/>' + f'<path class="gf-l" d="M{" L".join(f"{_nvx(i):.1f} {y(v):.1f}" for i, v in enumerate(V))}"/>'
            + ''.join(f'<circle class="gf-pt{" no-oro" if i == 10 else ""}" cx="{_nvx(i):.1f}" cy="{y(v):.1f}" r="{6 if i == 10 else 4}"/>' for i, v in enumerate(V))
            + ''.join(f'<text class="gf-m" x="{_nvx(i) + dx:.1f}" y="{y(V[i]) + dy:.1f}" text-anchor="{a}">{_gf_n(V[i], 2)}</text>' for i, dx, dy, a in ((0, -6, 19, 'start'), (4, 0, -11, 'middle'), (5, 0, 19, 'middle'), (10, 6, -13, 'end')))
            + '<g class="gf-ex">' + ''.join(f'<text x="{_nvx(i):.1f}" y="153">{2015 + i}</text>' for i in (0, 5, 10)) + '</g></svg></div>')
_NG['vida'] = _gf('vida', 'Esperanza de vida al nacer, en España', 'Años, de 2015 a 2025', _no_pan('Hombres o mujeres', [(q, _nvl(q)) for q in _nv]),
    'INE, Indicadores Demográficos Básicos. <a href="https://www.ine.es/dyngs/Prensa/MNP2025.htm" rel="noopener">Nota del 18 de noviembre de 2026</a>', ('Año', 'Todos', 'Mujeres', 'Hombres'), [(2015 + i,) + tuple(_gf_n(_nv[q][i], 2) for q in _nv) for i in range(11)],
    'La escala no empieza en cero: el salto parece más grande de lo que es.')
for _k in _NG: assert _k not in GRAF, _k
_NO_ALT = {}  # NN -> texto alternativo de la escena (se rellena al llegar las imagenes: noticias/alt.json)
if os.path.exists('noticias/alt.json'): _NO_ALT = json.load(open('noticias/alt.json', encoding='utf-8'))
NO_JS = r"""<script>(function(){[].forEach.call(document.querySelectorAll('.no .gf'),function(f){var B=[].slice.call(f.querySelectorAll('.gf-op button')),P=f.querySelectorAll('.no-pan');B.forEach(function(b){b.addEventListener('click',function(){B.forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});[].forEach.call(P,function(p){p.hidden=p.dataset.p!==b.dataset.v})})})});
var c=document.querySelector('.no-comp');if(c)c.addEventListener('click',function(){var d={title:document.querySelector('h1').textContent,url:location.href.split('#')[0]},s=c.querySelector('span'),o=s.textContent;function ya(t){s.textContent=t;setTimeout(function(){s.textContent=o},2200)}
if(navigator.share)navigator.share(d).catch(function(){});else if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(d.url).then(function(){ya('Enlace copiado')},function(){ya('Copia la dirección de arriba')});else ya('Copia la dirección de arriba')})})();</script>"""
def _no_nav(n):  # las diez, con la actual marcada
    return ('<nav class="no-nums" aria-label="Las diez noticias"><ol>' + ''.join(f'<li><a class="no-num" href="{x["arch"]}"{" aria-current=" + chr(34) + "page" + chr(34) if x["n"] == n else ""}><span>{x["n"]}</span><span class="oculto">. {x["corto"]}</span></a></li>' for x in NOT) + '</ol></nav>')
def _no_mini(x, c='no-mini'): return ilus(f'no-mini-{x["nn"]}', c)
def _no_ld(arch, tit, desc, og, extra=None):
    return {'@context': 'https://schema.org', '@type': 'Article', 'headline': tit, 'description': desc, 'url': WEB + arch, 'mainEntityOfPage': WEB + arch, 'datePublished': _NOF, 'dateModified': _NOF, 'inLanguage': 'es', 'author': PERSONA, 'image': f'{WEB}{og}',
            'publisher': {'@type': 'Organization', 'name': 'Fuerza Basada en Evidencia', 'url': WEB, 'logo': {'@type': 'ImageObject', 'url': WEB + 'icono-512.png'}}, **(extra or {})}
_NO_OG = []
def _no_remata(arch, cab, tit, ogt, ogs, desc, extra=None, sig=None):  # imagen de cabecera, firma, datos para buscadores e imagen para compartir
    h = open(f'{SAL}/{arch}', encoding='utf-8').read(); og = f'og/{arch[:-5]}.jpg'
    if 'class="marca-agua"' in h and ilus(cab): h = re.sub(r'<div class="marca-agua">.*?</svg></div>', ilus(cab), h, count=1, flags=re.S)
    m = re.search(r'(<header class="hero mini[^>]*>.*?<p class="sub">.*?</p>)', h, re.S)
    fi = (f'<p class="firma">{FIRMA_FOTO}<span class="firma-t"><span class="firma-q">Por <a href="quien-soy.html">Pelayo Fernández Cidón</a>, médico internista</span><span class="firma-m"><span class="firma-f">Publicado el <time datetime="{_NOF}" title="{fecha_es(_NOF)}">{_dmy(_NOF)}</time></span>'
          '<a class="firma-e" href="evidencia.html">Cómo trabajo la evidencia</a></span></span></p>')
    h = h[:m.end()] + fi + h[m.end():]
    h = h.replace('</head>', '<script type="application/ld+json">' + json.dumps(_no_ld(arch, tit, desc, og, extra), ensure_ascii=False) + '</script></head>', 1)
    a = f'<meta property="og:image" content="{WEB}og.png">'; assert h.count(a) == 1
    if sig: h, _k = re.subn(r'(<nav class="sigue".*?<a class="der" href=")[^"]*("><small>Siguiente</small><b>)[^<]*', lambda q: q.group(1) + sig[0] + q.group(2) + _ah.escape(sig[1]), h, count=1, flags=re.S); assert _k == 1
    open(f'{SAL}/{arch}', 'w', encoding='utf-8').write(h.replace(a, f'<meta property="og:image" content="{WEB}{og}">'))
    _NO_OG.append({'f': og, 't': ogt, 's': ogs, 'e': '10 buenas noticias de 2026', **({'i': cab} if os.path.exists(f'web-img/{cab}.webp') else {})})
GRAF.update(_NG)
for _x in NOT:
    _esc = ilus(f'no-esc-{_x["nn"]}', 'no-esc'); _md = _x['cuerpo']
    _ind = []; _h = _art_html(_md, _ind); assert '{{' not in _h, _x['slug']
    if _esc:  # la escena va delante de «La letra pequeña»
        _esc = f'<figure class="no-fig">{_esc.replace("alt=" + chr(34) * 2, "alt=" + chr(34) + _ah.escape(_NO_ALT.get(_x["nn"], ""), quote=True) + chr(34), 1)}</figure>'
        _i = _h.index('<h2 id="s-la-letra-pequena"'); _h = _h[:_i] + _esc + _h[_i:]
    _sg = NOT[_x['n'] % 10]; _tem = next((t for t in TEMAS if t['id'] == _x['tema']), None)
    _fi = '<dl class="no-ficha">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in _x['ficha']) + '</dl>'
    _rel = ''.join(f'<li><a href="{u}">{ {"fuerza-45.html": "Fuerza a partir de los 45", "fuerza-espana.html": "Radiografía de la fuerza en España"}.get(u) or _ah.escape(_art_rel(u)[0])}</a></li>' for u in _x['rel'])
    _cu = f'''<section class="art-s"><div class="in art-in">
<article class="art prosa no">
{_fi}
{_h}
<p class="art-firma">{RUBRICA}</p>
<p class="no-pie"><button type="button" class="btn no-comp"><span aria-live="polite">Compartir esta noticia</span></button></p>
<a class="art-sig no-sig sube" href="{_sg['arch']}">{_no_mini(_sg)}<span class="no-sig-t"><small>{'Vuelve a la primera' if _x['n'] == 10 else 'Siguiente buena noticia'}</small><b>{_ah.escape(_sg['corto'])}</b><span>{_sg['revista']}</span></span></a>
{_no_nav(_x['n'])}
</article>
<div class="art-lado"><nav class="art-indice sube" aria-label="En esta noticia"><p class="art-rel-t">En esta noticia</p><ol>{"".join(f'<li><a href="#{i_}">{_ah.escape(t, quote=False)}</a></li>' for i_, t in _ind)}</ol></nav>
<div class="art-rel sube"><p class="art-rel-t">Sigue por aquí</p><ul>{_rel}</ul></div>
<p class="art-mas"><a class="enl" href="{NOH}">Las 10 buenas noticias de 2026</a></p></div>
</div></section>{ART_IND_JS}
{_bc_bloque(_tem)}{NO_JS}'''
    SEC_SIG[_x['arch']] = ((NOH, 'Las 10 buenas noticias'), (_sg['arch'], _sg['corto']))
    pagina(_x['arch'], _x['corto'], _x['desc'], _ah.escape(_x['titulo']), f'Buena noticia {_x["n"]} de 10 · {_x["revista"]}', _cu, padre=(NOH, 'Buenas noticias'))
    _no_remata(_x['arch'], f'no-cab-{_x["nn"]}', _x['corto'], _x['titulo'].rstrip('.'), f'Buena noticia {_x["n"]} de 10. {_x["revista"]}.', _x['desc'], {'isPartOf': {'@type': 'CollectionPage', 'name': '10 buenas noticias de 2026', 'url': WEB + NOH}}, (_sg['arch'], _sg['corto']))
for _k in _NG: del GRAF[_k]
# --- la portada de las diez ---
_NDES = 'Diez buenas noticias de 2026 sobre ejercicio, salud y cuidarse, explicadas por un médico internista. Cada una, con su fuente y su letra pequeña.'
_NGAN = {1: '10 %', 2: '2 días', 3: '90 min', 4: '73 ensayos', 5: '10 de 10', 6: '+4,7 kg', 7: '+25 kg', 8: '11 min', 9: '63 de 100', 10: '84,05 años'}
_NFRA = {1: 'menos muertes, con cinco minutos más al día', 2: 'por semana, y casi ningún detalle más', 3: 'de fuerza a la semana, un 13 % menos de mortalidad', 4: 'el ejercicio alivia, y no sustituye', 5: 'tipos de ejercicio bajan la tensión', 6: 'en press de banca, entrenando con el fármaco',
         7: 'en la prensa, con 74 años de media', 8: 'más de sueño, y un poco de lo demás', 9: 'hicieron deporte en el último año', 10: 'de esperanza de vida, un nuevo máximo'}
_nhc = f'''<section class="art-s"><div class="in no-in">
<p class="no-lead sube">No todo lo que deja el año son malas noticias. Aquí van diez buenas sobre moverse, entrenar la fuerza y cuidarse. En todas hay un apartado que casi nunca sale en los titulares: la letra pequeña.</p>
<ol class="no-lista">{"".join(f'<li class="sube"><a class="no-tarj" href="{x["arch"]}">{_no_mini(x)}<span class="no-t"><small>{x["n"]} · {x["revista"].split(",")[0]}</small><b class="no-tit">{_ah.escape(x["corto"])}</b><span class="no-dato"><strong>{_NGAN[x["n"]]}</strong> {_NFRA[x["n"]]}</span></span></a></li>' for x in NOT)}</ol>
<p class="no-nota">Las cifras se comprobaron en su fuente original el {fecha_es(_NOF)}. Es divulgación: no sustituye a la valoración de tu médico.</p>
</div></section>
{_bc_bloque(None)}'''
SEC_SIG[NOH] = (('aprende.html', 'Aprende'), (NOT[0]['arch'], NOT[0]['corto']))
pagina(NOH, '10 buenas noticias de 2026', _NDES, '10 buenas noticias de 2026.', 'Lo mejor que deja el año en ejercicio, salud y cuidarse. Cada una, con su fuente.', _nhc, padre=('aprende.html', 'Aprende'))
_no_remata(NOH, 'web-buenas-noticias-2026', '10 buenas noticias de 2026', '10 buenas noticias de 2026', 'Ejercicio, salud y cuidarse. Cada una, con su fuente.', _NDES, {'hasPart': [{'@type': 'Article', 'headline': x['corto'], 'url': WEB + x['arch']} for x in NOT]}, (NOT[0]['arch'], NOT[0]['corto']))
# --- compartir, buscador, sitemap y desde donde se llega ---
_nl = {x['f'] for x in _NO_OG}; _ol = [x for x in json.load(open(_olf, encoding='utf-8')) if x['f'] not in _nl] + _NO_OG
open(_olf, 'w', encoding='utf-8').write(json.dumps(_ol, ensure_ascii=False))
_ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8'))
_ix.append({'t': '10 buenas noticias de 2026', 'u': NOH, 'd': _NDES, 'k': 'buenas noticias 2026 resumen del año salud ejercicio estudios', 'y': 'Artículo'})
_ix += [{'t': x['corto'], 'u': x['arch'], 'd': x['desc'], 'k': 'noticia buena noticia 2026 ' + x['claves'], 'y': 'Artículo'} for x in NOT]
open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':')))
for _a in [NOH] + [x['arch'] for x in NOT]: FECHAS[_a] = _NOF; SEC_PAGS.append(_a)
def _no_en(n, t=None): x = NOT[n - 1]; return f'<a href="{x["arch"]}">{t or _ah.escape(x["corto"])}</a>'
_parchea('aprende.html', '<a href="novedades.html">Novedades</a>', f'<a href="{NOH}">10 buenas noticias de 2026</a><a href="novedades.html">Novedades</a>')
for _a, _n in (('video-lo-que-importa-en-fuerza.html', 2), ('video-tension-alta-y-pesas.html', 5), ('boletin-anti-miostatina-y-fuerza.html', 6), ('boletin-la-fuerza-de-tus-padres.html', 7), ('video-once-minutos-mas-de-sueno.html', 8)):
    _parchea(_a, '<p class="art-rel-t">Pruébalo tú</p><ul>', f'<p class="art-rel-t">Pruébalo tú</p><ul><li>{_no_en(_n)}</li>')
print('buenas noticias:', len(NOT), '· cabeceras:', sum(os.path.exists(f'web-img/no-cab-{x["nn"]}.webp') for x in NOT), '· escenas:', sum(os.path.exists(f'web-img/no-esc-{x["nn"]}.webp') for x in NOT))
