# Página de las animaciones y, en los artículos que llevan una, el guion que las mueve. Lo ejecuta interior.py después de revista.py.
for _k, _e in _AN.items():
    if not os.path.exists(f'{SAL}/{_e["w"]}'): print('AVISO animaciones: no existe', _e['w'])
pagina('animaciones.html', 'Animaciones', 'Ocho ideas sobre fuerza y salud en menos de medio minuto cada una: la prueba de la silla, los pasos, la tensión, la proteína y más. Cada una, con su estudio.',
  'Explicado en medio minuto.', 'Un dato por animación, con su estudio al lado.', f'''
<section><div class="in"><h2 class="oculto">Las animaciones</h2><div class="an-g">{"".join(_an_fig(k) for k in _AN)}</div>
<p class="sec-enl sube"><b>Sigue por aquí</b><a href="mapa-evidencia.html">Mapa de la evidencia</a><a href="herramientas.html">Herramientas</a><a href="videos.html">Vídeos</a></p></div></section>{ANIM_JS}''',
  cta='<div class="cta"><a class="btn claro" href="#anim-silla">Verlas</a></div>', padre=('aprende.html', 'Aprende'))
_ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8'))
_ix.append({'t': 'Animaciones', 'u': 'animaciones.html', 'd': 'Ocho ideas sobre fuerza y salud, en medio minuto cada una.', 'k': 'animación dibujo explicación corto', 'y': 'Página'})
open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':')))
SEC_PAGS += ['animaciones.html']
