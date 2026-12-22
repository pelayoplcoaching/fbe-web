# Guías gratuitas (22/12/2026): guias-gratis.html, todas en una página. Las quince de guias_web.py y las de carpeta suelta (guia-*/), cuyas
# portadas están en guias-pdf/portadas/. Una guía sale sola cuando el vídeo que la lleva ya está en videos-extra.json (la tarea de los lunes),
# así que las de los vídeos sin publicar no se adelantan. Lo ejecuta interior.py después de guias_web.py. Estilos .gg-* en dic.css.
GG = [('medir', 'Mide tu fuerza', [
        ('pruebas', '', 'Silla, flexiones, escaleras y barra: tu nota y qué mejorar primero.'),
        ('guia-fuerza-segun-nivel', '¿Cuánta fuerza deberías tener a los 40, 50 y 60?', 'Mano, silla y flexiones, con números por edad y una hoja para un año.'),
        ('guia-fuerza-padres', 'La fuerza de tus padres', 'La prueba de la silla, cuatro ejercicios en casa y la hoja para la nevera.'),
        ('guia-cinco-casillas', 'Las cinco casillas a los 50', 'Cinco pruebas, tu hoja para hoy y para dentro de doce semanas y la tabla del suelo.'),
        ('sarcopenia', '', 'Las 37 recomendaciones de los internistas europeos, en cristiano.')]),
      ('empezar', 'Empieza o vuelve', [
        ('guia-primeras-semanas', 'Cómo empezar: las primeras 4 semanas', 'Lo que importa al empezar y tus cuatro semanas, sesión a sesión.'),
        ('guia-dos-dias', 'Dos días de gimnasio a la semana', 'Las dos sesiones, una alternativa por ejercicio y la hoja de registro.'),
        ('guia-ultima-serie', 'La última serie y la hoja de doce semanas', 'La prueba de la última serie, la tabla de proteína y una hoja para apuntar pesos y repeticiones.'),
        ('volver', 'Volver al gimnasio a los 40', 'Doce semanas, con qué peso empezar y cuándo subirlo.'),
        ('guia-mes-a-mes', 'Un año de fuerza, mes a mes', 'Qué notas en cada tramo, qué es en realidad y tu hoja de marcas.'),
        ('guia-plan-navidad', 'El plan mínimo para no perder músculo en Navidad', 'Una sesión de cinco ejercicios y tres semanas en una hoja.')]),
      ('comer', 'Come y suplementa', [
        ('proteina', '', 'Tu cifra y cómo repartirla, en cuatro pasos.'),
        ('creatina', 'Creatina: doce respuestas', 'Las dudas de vuestros comentarios, con el estudio al lado.'),
        ('comer', '', 'Qué hacer según dónde te pille la comida, con su cifra real.'),
        ('suplementos-1', '', 'Seis botes, uno a uno. Y los dos por los que yo sí pago.'),
        ('suplementos-2', '', 'La saga entera: doce botes y los cuatro que pasan mi filtro.'),
        ('alcohol', '', 'Un estudio y un informe que se contradicen, y cómo leer los dos.')]),
      ('salud', 'Salud y medicación', [
        ('tension', '', 'Cuándo entrenar y cuándo no, y tu pastilla, una por una.'),
        ('rodilla', '', 'Dos preguntas para saber si sigues o paras.'),
        ('analitica', '', 'Los cinco análisis que tu chequeo no incluye y los tres que ya tienes.'),
        ('grasa-visceral', '', 'Una cinta, tres números de tu analítica y lo que la mueve.'),
        ('guia-cintura', 'La cinta y el plan de la semana', 'Dónde va la cinta, los dos cortes, las cinco casillas para tu médico y el plan en una hoja.'),
        ('guia-testosterona', 'La tabla de los botes y la hoja de la analítica', 'La tabla de ingredientes en tres columnas, lo que la sube de verdad y la hoja de la analítica para tu médico.'),
        ('hospital', '', 'Seis semanas en casa antes de un ingreso.'),
        ('miostatina', 'Lo que la FDA ha aprobado de verdad', 'La noticia, y qué hacer si estás con Ozempic o tirzepatida.')])]
from PIL import Image as _GGI
_gg_ya = {v.get('g', '').replace('https://fuerzabasadaenevidencia.com/', '').rstrip('/') for k, v in _VXJ.items() if k in {x['id'] for x in VIDS} and isinstance(v, dict)}
_gg_vistas = {i for _, _, l in GG for i, _, _ in l if not i.startswith('guia-')}
for _i in _GW:
    if _i[0] != '_' and _i not in _gg_vistas: print('AVISO guías gratuitas: falta colocar', _i, 'en guias_gratis.py')
def _gg_una(i, t, x):
    """(dirección, título, frase, páginas, portada) o None si su vídeo aún no ha salido"""
    if i.startswith('guia-'):
        if i not in _gg_ya: return None
        n = int(re.search(r'Pages:\s+(\d+)', _asp.run(['pdfinfo', next(f'../{i}/{f}' for f in os.listdir(f'../{i}') if f.endswith('.pdf'))], capture_output=True, text=True, check=True).stdout)[1])
        u, p, a = i + '/', f'guias-pdf/portadas/{i}.webp', i
    else:
        f = _GW[i]; a = f['archivo']; n = _GWP[i]['n']; u, p = a + '.html', f'{SAL}/pdf/{a}-0.webp'
        t = t or _gs['frase'](json.load(open(f'guias-pdf/datos/{i}.json', encoding='utf-8'))['titulo'])
    im = _GGI.open(p).convert('RGB'); im.resize((400, round(400 * im.height / im.width)), _GGI.LANCZOS).crop((0, 0, 400, 566)).save(f'{SAL}/img/gg-{a}.webp', quality=80, method=6)
    return u, t, x, n, f'img/gg-{a}.webp'
_gg = [(k, h, [y for y in (_gg_una(*z) for z in l) if y]) for k, h, l in GG]; GG_N = sum(len(l) for _, _, l in _gg)
def _gg_c(g): return f'<li><a href="{g[0]}"><img src="{g[4]}" alt="" width="400" height="566" loading="lazy" decoding="async"><b>{_html.escape(g[1], quote=False)}</b><span>{_html.escape(g[2], quote=False)}</span><small>PDF · {g[3]} páginas</small></a></li>'
SEC_SIG['guias-gratis.html'] = (('aprende.html', 'Aprende'), ('herramientas.html', 'Herramientas'))
pagina('guias-gratis.html', 'Guías gratuitas', f'{GG_N} guías gratuitas en PDF sobre fuerza, proteína, suplementos, tensión, rodilla o analíticas, escritas por un médico internista y con sus estudios.',
  'Guías gratuitas.', f'{GG_N} guías en PDF, una por vídeo, con sus estudios al final. Elige la tuya: te pido el correo para mandártela.', f'''
<section><div class="in"><nav class="pr-i" aria-label="Temas">{"".join(f'<a href="#{k}"{chr(32) + 'aria-current="true"' if n == 0 else ''}>{h}</a>' for n, (k, h, l) in enumerate(x for x in _gg if x[2]))}</nav>
{"".join(f'<div class="gg-g sube" id="{k}"><h2>{h}</h2><ul class="gg-l">{"".join(map(_gg_c, l))}</ul></div>' for k, h, l in _gg if l)}
<p class="gw-n">Con la guía te llega también el boletín de los domingos. Te das de baja cuando quieras. Son información general, no una prescripción para tu caso: si tienes una enfermedad o tomas medicación, coméntalo con tu médico.</p>
<p class="sec-enl sube"><b>Sigue por aquí</b><a href="videos.html">Los vídeos</a><a href="guias.html">Las guías de pago</a><a href="preguntas.html">Preguntas que me hacéis</a></p></div></section>''',
  cta='<div class="cta"><a class="btn claro" href="#medir">Ver las guías</a></div>', padre=('aprende.html', 'Aprende'),
  lado='<div class="gg-a" aria-hidden="true">' + ''.join(f'<img src="img/gg-{a}.webp" alt="" width="400" height="566"{p}>' for a, p in (('guia-tu-numero-de-proteina', ''), ('guia-tu-analitica-con-evidencia', ''), ('guia-creatina-doce-respuestas', ' fetchpriority="high"'))) + '</div>',
  extra='<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Guías gratuitas', 'url': WEB + 'guias-gratis.html', 'inLanguage': 'es', 'author': PERSONA,
    'mainEntity': {'@type': 'ItemList', 'numberOfItems': GG_N, 'itemListElement': [{'@type': 'ListItem', 'position': n, 'name': g[1], 'url': WEB + g[0]} for n, g in enumerate((g for _, _, l in _gg for g in l), 1)]}}, ensure_ascii=False) + '</script>')
_h = open(f'{SAL}/guias-gratis.html', encoding='utf-8').read(); _m = f'<meta property="og:image" content="{WEB}og.png">'; assert _h.count(_m) == 1
open(f'{SAL}/guias-gratis.html', 'w', encoding='utf-8').write(_h.replace(_m, f'<meta property="og:image" content="{WEB}og/guias-gratis.jpg">'))
_ol = [x for x in json.load(open(_olf, encoding='utf-8')) if x['f'] != 'og/guias-gratis.jpg'] + [{'f': 'og/guias-gratis.jpg', 't': 'Guías gratuitas', 's': f'{GG_N} guías en PDF sobre fuerza, comida, suplementos y salud, con sus estudios.', 'e': 'Para descargar', 'i': 'web-guias'}]; open(_olf, 'w', encoding='utf-8').write(json.dumps(_ol, ensure_ascii=False))
_ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8')); _ix.append({'t': 'Guías gratuitas', 'u': 'guias-gratis.html', 'd': f'{GG_N} guías en PDF, una por vídeo.', 'k': 'guía gratis pdf descargar descarga', 'y': 'Página'})
for _, _, _l in _gg: _ix += [{'t': g[1], 'u': g[0], 'd': g[2], 'k': 'guía gratis pdf descargar', 'y': 'Guía gratis'} for g in _l]
open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':')))
SEC_PAGS += ['guias-gratis.html']
print('guías gratuitas, juntas:', GG_N)
