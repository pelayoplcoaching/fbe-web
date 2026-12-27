# ===== Curso para el público general, medirse a partir de los 45 (27/12/2026): curso-45.html =====
# Encargo de Pelayo del 27/12/2026, 18:24: «Cuando acabes con el curso, móntale la página web y prepárame los guiones de todas y cada una de las clases».
# OCULTA mientras CN_PUBLICA sea False: noindex, sin enlaces, fuera del buscador y del mapa, con el aviso de borrador. No encender sin su OK (FBE_CURSO45=1).
# De este curso NO hay nada decidido todavía salvo el temario y el nombre: ni precio, ni minimo de alumnos, ni fecha (el nombre lo eligio el 27/12/2026). Lo que va con _cn_pp() es propuesta mia
# (casi todo, copiado de lo que el decidio para el otro curso) y sale con la etiqueta «por confirmar». Con FBE_CURSO45=1 el generador se para si falta algo.
# El temario (curso45-temario.json) son los titulos, la pregunta con la que abre cada clase y lo que se apunta. El material (diapositivas y guias) es de pago
# y NO esta en este repositorio. Las seis diapositivas y las tres paginas de la guia que se enseñan son de la clase 2.1 (web-img/c45-*.webp).
# Los cuatro personajes son inventados y asi se dice. Estilos al final de equi.css, prefijo c45- (y las piezas csn- del otro curso). Va detras de curso.py: usa sus ayudas.
# Decisiones y pasos para abrir: doc del proyecto «claude/curso-numeros-estado.md».
CN = 'curso-45.html'; CN_PUBLICA = os.environ.get('FBE_CURSO45') == '1'
CN_NOMBRE = 'Pasa la ITV: tu cuerpo a partir de los 45'   # elegido por Pelayo el 27/12/2026, 19:22
CN_PRECIO = CN_DESPUES = CN_MINIMO = None   # sin decidir
CN_RESERVA = CN_LIMITE = None               # direccion de la reserva y fecha tope, cuando existan
CN_CONFIRMADO = False    # True cuando confirme lo que va con _cn_pp() y haya leido la clase 2.1
if CN_PUBLICA: assert CN_CONFIRMADO and CN_NOMBRE and CN_PRECIO and CN_MINIMO and CN_RESERVA and CN_LIMITE, 'curso45.py: falta el nombre, el precio, el minimo, la reserva, la fecha tope o confirmar lo marcado'
_CN_T = json.load(open('curso45-temario.json', encoding='utf-8')); _cn_n = sum(len(m['c']) for m in _CN_T); _cn_tot = _cn_n + 2   # mas la bienvenida y el cierre
assert _cn_n == 27 and len(_CN_T) == 6, 'curso45.py: el temario ya no son 27 clases en seis modulos'
def _cn_pp(t): return t if CN_CONFIRMADO else f'{t} <em class="csn-pp">por confirmar</em>'
_cn_pd = '<em class="csn-pp">por decidir</em>'
def _cn_tit(k): return _CN_T[int(k[0]) - 1]['c'][int(k[2]) - 1][0]
_CN_DES = f'Curso en línea para medirte en casa a partir de los 45: {_cn_tot} clases y {_cn_tot} guías para saber cómo estás de fuerza, de fondo, de cintura y de tensión, y qué mejorar primero.'
_cn_borr = '' if CN_PUBLICA else ('<section class="csn-borr"><div class="in"><div><b>Borrador. Solo la ve quien tiene el enlace.</b>'
    '<p>Antes de abrirla faltan cuatro cosas: poner el precio y el mínimo de alumnos, leer la clase 2.1 (es la que se enseña), dar el visto bueno a lo marcado como «por confirmar» y montar la reserva.</p></div></div></section>')
# La cabecera: la hoja con los diez numeros. Se marca lo que ya te sabes; ni se guarda ni se manda.
_CN_H = [('Levantarme cinco veces de la silla', 's'), ('A una pierna', 's'), ('Subir cuatro pisos', 's'), ('Pulso en reposo', 'lat/min'), ('Tensión en casa', 'mmHg'), ('Cintura', 'cm'), ('Horas de sueño', 'h'), ('Glucosa', 'mg/dl'), ('Colesterol LDL', 'mg/dl'), ('Lo que quiero mejorar', '')]
_CN_LADO = ('<form class="c45-hoja" id="c45-hoja" aria-labelledby="c45-ht"><h2 id="c45-ht">¿Cuántos de estos números te sabes?</h2><p>Marca los que puedas decir sin mirar.</p><ul>'
    + ''.join(f'<li><label><input type="checkbox"><b>{a}</b><span>{b or "&#8203;"}</span></label></li>' for a, b in _CN_H)
    + '</ul><p class="c45-res" role="status">No se guarda ni se manda a ningún sitio.</p></form>')
_CN_CUATRO = [('ines', 'Inés, 46', 'Entrena cuatro días y duda de todo. El reloj le amarga la mañana.', '3.2'),
    ('andres', 'Andrés, 49', 'Oficina, coche y doce cañas por semana. Llega arriba sin poder hablar.', '3.1'),
    ('mercedes', 'Mercedes, 56', 'Anda una hora al día y no puede abrir un tarro.', '2.2'),
    ('paco', 'Paco, 67', 'Dos pastillas, se apoya para levantarse y quiere coger a su nieta.', '2.1')]
_cn_cuatro = ''.join(f'<li>{ilus("c45-" + i, "c45-quien")}<h3>{a}</h3><p>{b}</p><a href="#modulo-{k[0]}"><small>Empezaría por la {k}</small><b>{_cn_tit(k)}</b></a></li>' for i, a, b, k in _CN_CUATRO)
_CN_VIS = [('Un caso', 'Con uno de los cuatro.', 'Diapositiva «Paco se apoya para levantarse»: tiene 67 años, toma una pastilla para la tensión y otra para el colesterol, anda todos los días y no ha hecho fuerza nunca. Tres preguntas: si es el sofá o son las piernas, cómo lo comprueba y qué hace'),
    ('La prueba', 'Paso a paso, con dibujos.', 'Diapositiva «Cómo se hace, en tres pasos»: sentado con los brazos cruzados, de pie del todo, y otra vez hasta cinco'),
    ('Con quién te comparas', 'Con gente de tu edad.', 'Diapositiva «Lo normal a tu edad»: tabla de segundos por edad y sexo, de los 50 a los 69 años'),
    ('Los estudios', 'Con su letra pequeña debajo.', 'Diapositiva «A los 53 años ya se nota», de un estudio con 2.766 británicos: quién entró, qué se hizo, qué salió y un aviso de que es una asociación'),
    ('Qué haces hoy', 'Según lo que te haya salido.', 'Diapositiva «Qué haces hoy con tu número»: tabla con cuatro resultados posibles, qué quiere decir cada uno y qué se hace'),
    ('Las preguntas', 'Con cada respuesta explicada.', 'Diapositiva «Comprueba lo que sabes», con dos preguntas de tres opciones')]
def _cn_img(n, clase, alt): return ilus(n, clase).replace('alt=""', f'alt="{alt}"', 1)
_cn_vis = ''.join(f'<li{" class=\"si\"" if i == 1 else ""}><button type="button" aria-pressed="{"true" if i == 1 else "false"}"><b>{a}</b><span>{b}</span></button>'
    f'<a href="img/c45-clase-{i}.webp" aria-label="Ver grande la diapositiva: {a}">{_cn_img(f"c45-clase-{i}", "csn-lam", c)}</a></li>' for i, (a, b, c) in enumerate(_CN_VIS, 1))
def _cn_mod(m):
    li = ''.join(f'<li><i>{m["n"]}.{k}</i><b>{a}</b><span>{b}</span><em><b>Apuntas:</b> {c[0].lower() + c[1:] if not c.startswith("LDL") else c}</em></li>' for k, (a, b, c) in enumerate(m['c'], 1))
    return (f'<details class="csn-mod" id="modulo-{m["n"]}"{" open" if m["n"] == 2 else ""}><summary>{ilus("c45-mod-" + str(m["n"]), "csn-mini")}<i>{m["n"]}</i><span><b>{m["t"]}</b></span><em>{len(m["c"])} clases</em></summary>'
            f'<p>{m["d"]}</p><ol>{li}</ol></details>')
_CN_PAG = [('El número', 'Con la fecha y cómo lo mediste.'), ('Qué quiere decir', 'Comparado con la gente de tu edad y contigo.'), ('Qué haces', 'Una sola cosa.'), ('Cuándo repites', 'Casi siempre, a los tres meses.')]
_CN_PASOS = [('El día que reservas', 'No pagas nada', 'Dejas tu tarjeta. Hasta el día del cobro puedes anular la reserva.'),
    ('Con los alumnos que hacen falta' if not CN_MINIMO else f'Con {CN_MINIMO} alumnos', 'Se cobra y empiezo a grabar', 'Si no se llega, no se cobra a nadie.'),
    ('Cada mes', 'Sale un módulo', 'Son seis. Cada clase, con su guía.'), ('Al final', 'Te vuelves a medir', 'Las mismas pruebas, tres meses después de empezar tu plan.')]
_CN_FICHA = [('Qué necesitas', 'Una silla sin ruedas, el móvil de cronómetro, una cinta de costura y un boli. Más adelante, un tensiómetro de brazo (prestado vale) y tu última analítica.'),
    ('Quién espera', 'Si te duele el pecho con un esfuerzo, te desmayas o te ahogas, no te midas nada: pide cita. La lista entera está en la clase 1.2.'),
    ('Lo que no es', 'Una consulta. El curso no te diagnostica ni te cambia una pastilla. Te enseña a llegar a tu médico con los deberes hechos.'),
    ('Precio', f'{CN_PRECIO} € en la preventa y {CN_DESPUES} € cuando esté grabado, con el IVA incluido.' if CN_PRECIO else f'Lo verás aquí antes de reservar. {_cn_pd}'),
    ('Entrega', _cn_pp('Un módulo al mes, desde que haya alumnos suficientes.')),
    ('Fecha tope', f'Si {CN_LIMITE} no hay {CN_MINIMO} alumnos, las reservas se anulan solas.' if CN_LIMITE else f'La verás aquí antes de reservar. {_cn_pd}'),
    ('Si te arrepientes', _cn_pp('Antes del cobro, anulas la reserva y ya está. Después, tienes 14 días desde que sale el primer módulo para pedir que te devuelva todo.')),
    ('Si no lo termino', _cn_pp('Te devuelvo la parte de los módulos que falten.')),
    ('Acceso', _cn_pp('Un año desde que sale el último módulo. Las guías en PDF son tuyas.'))]
_CN_FAQ = [('¿Tengo que saber de medicina?', 'No. Las palabras raras se explican en la clase en la que salen, y la guía las repite al final.'),
    ('¿Y si no he hecho ejercicio nunca?', 'Es para ti también. Las pruebas se hacen con una silla y una escalera, y si una no te sale, eso ya es tu primer dato.'),
    ('¿Cuánto dura cada clase?', 'Entre diez y quince minutos, y la prueba que toca casi siempre lleva menos de cinco. Con dos clases por semana lo acabas en unos tres meses y medio.'),
    ('¿Y si tengo una enfermedad o tomo pastillas?', 'La clase 1.2 es la primera que tienes que ver: te ayuda a saber si puedes empezar hoy o si te falta una llamada a tu médico. Ninguna clase te pide que cambies una pastilla.'),
    ('Tengo menos de 45. ¿Me sirve?', 'Casi todo, sí. Algunas tablas empiezan a los 50, y las revisiones de la clase 5.6 van por edad.'),
    ('¿Inés, Andrés, Mercedes y Paco existen?', 'No. Son inventados, y sus cifras también, para no usar datos de nadie.'),
    ('¿De dónde salen las cifras?', 'De más de 200 fuentes, casi todas estudios publicados. Cada una va con su cita, su enlace y su letra pequeña.'),
    ('¿Es lo mismo que la asesoría?', 'No. El curso es igual para todos y no lleva seguimiento. Si quieres un plan hecho para ti, está en <a href="programas.html">Programas</a>.')]
_cn_btn = (f'<a class="btn claro" href="{CN_RESERVA}">Reservar mi plaza</a>' if CN_RESERVA else '<p class="csn-aun">La reserva todavía no está abierta.</p>')
_cn_pv = (f'<p class="csn-pv"><small>Precio de preventa</small><b>{CN_PRECIO} €</b><span>IVA incluido. Cuando esté grabado, {CN_DESPUES} €.</span></p>' if CN_PRECIO
    else f'<p class="csn-pv"><small>Precio de preventa</small><span class="c45-sin">Todavía sin precio</span><span>{_cn_pd}</span></p>')
_CN_JS = """<script>(function(){var D=document,V=D.getElementById('csn-vis'),H=D.getElementById('c45-hoja');
if(V)V.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;[].forEach.call(V.children,function(l){var s=l.contains(b);l.classList.toggle('si',s);l.querySelector('button').setAttribute('aria-pressed',s?'true':'false')})});
if(H){var C=H.querySelectorAll('input'),R=H.querySelector('.c45-res');H.addEventListener('submit',function(e){e.preventDefault()});
H.addEventListener('change',function(){var n=[].filter.call(C,function(c){return c.checked}).length,t=C.length,f=t-n;
R.innerHTML=n===0?'Ninguno todavía. Es lo normal: para eso está el curso.':n===t?'<b>Los '+t+'.</b> Entonces te falta usarlos: empieza por el módulo 6.':'<b>'+n+' de '+t+'.</b> '+(f===1?'El que te falta lo sacas':'Los otros '+f+' los sacas')+' en el curso, uno a uno.'})}
function abre(){var d=/^#modulo-\\d$/.test(location.hash)&&D.querySelector(location.hash);if(d)d.open=true}
D.addEventListener('click',function(e){var a=e.target.closest('a[href^="#modulo-"]');if(a){var d=D.querySelector(a.getAttribute('href'));if(d)d.open=true}});
window.addEventListener('hashchange',abre);abre()})();</script>"""
_CN_LD = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'Course', 'name': CN_NOMBRE, 'description': _CN_DES, 'inLanguage': 'es', 'url': WEB + CN,
    'provider': {'@type': 'Person', 'name': 'Pelayo Fernández Cidón', 'url': WEB + 'quien-soy.html'}, 'offers': {'@type': 'Offer', 'category': 'Paid', 'price': CN_PRECIO, 'priceCurrency': 'EUR', 'availability': 'https://schema.org/PreOrder', 'url': WEB + CN + '#preventa'},
    'hasCourseInstance': {'@type': 'CourseInstance', 'courseMode': 'Online'}}, ensure_ascii=False) + '</script>'
TAB_VENTA.add(CN)
_CN_FIJO = f'<a class="arriba" id="arriba" href="#contenido" aria-label="Volver arriba">{ico("sube")}</a>\n<div class="fijo" id="fijo"><a class="sec" href="#temario">Temario</a><a class="btn claro" href="#preventa">Ver la preventa</a></div>'
pagina(CN, 'Pasa la ITV', _CN_DES, CN_NOMBRE + '.', 'Un curso para hacerte en casa la revisión que sí le haces al coche: fuerza, fondo, cintura, tensión y analítica. Y para elegir qué arreglas primero.', f'''
{_cn_borr}
<section id="para-quien"><div class="in"><div class="entrada sube"><h2>¿A quién te pareces?</h2><p>En cada clase sale uno de los cuatro. Son inventados, pero seguro que conoces a alguien así.</p></div>
  <ul class="c45-cuatro sube">{_cn_cuatro}</ul>
</div></section>
<section class="hoja" id="clase"><div class="in"><div class="entrada sube"><h2>Una clase, por dentro</h2><p>Esta es la 2.1, «{_cn_tit("2.1")}». Todas acaban igual: con un dato tuyo apuntado.</p></div>
  <ol class="csn-vis sube" id="csn-vis">{_cn_vis}</ol>
  <div class="csn-guia sube"><div class="csn-hojas">{_cn_img("c45-guia-3", "csn-hoja", "Página de la guía con la tabla de segundos por edad y dos estudios")}{_cn_img("c45-guia-2", "csn-hoja", "Página de la guía con la prueba de la silla en cinco pasos")}{_cn_img("c45-guia-1", "csn-hoja", "Portada de la guía de estudio de la clase 2.1")}</div>
    <div><h3>Y su guía en PDF</h3><p>De 8 a 10 páginas por clase, para hacer la prueba con el papel delante.</p><ul class="marcas"><li>El resumen, en un minuto</li><li>La prueba, paso a paso</li><li>Una hoja para apuntar y para llevar a tu médico</li><li>Las fuentes, con su enlace</li></ul></div></div>
  <p class="c45-prueba sube">¿Quieres probar una ahora? La de la silla está gratis en la web: <a href="test-silla.html">hazla en un minuto</a>.</p>
</div></section>
<section id="temario"><div class="in"><div class="entrada sube"><h2>El temario</h2><p>Seis módulos y {_cn_n} clases, más una de bienvenida y otra de cierre. Cada clase abre con una pregunta y acaba con una casilla rellena.</p></div>
  <div class="csn-tem c45-tem sube">{"".join(_cn_mod(m) for m in _CN_T)}</div>
</div></section>
<section class="hoja" id="cuaderno"><div class="in">
  <div class="c45-dos sube"><div><div class="entrada"><h2>Lo que te llevas es un cuaderno</h2><p>Con tus números, no con los míos. Una página para cada uno, con cuatro cosas.</p></div><dl class="c45-pag">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in _CN_PAG)}</dl></div>{ilus("c45-cuaderno", "csn-esc")}</div>
  <div class="c45-dos sube">{ilus("c45-sofa", "csn-esc")}<div><div class="entrada"><h2>Con dos clases por semana, tres meses y medio</h2></div><div class="prosa"><p>Las ves donde quieras, también en la tele. Entre una y otra hay tiempo para hacer la prueba con calma.</p><p>Si te mides todo en un fin de semana, el lunes no habrás cambiado nada.</p></div></div></div>
</div></section>
<section id="preventa"><div class="in"><div class="csn-ab"><div class="entrada sube"><h2>Cómo funcionará la preventa</h2><p>Las {_cn_tot} clases ya están escritas. Se graban cuando haya gente que las quiera. {"" if CN_CONFIRMADO else '<em class="csn-pp">por confirmar</em>'}</p></div>{ilus("c45-reserva", "csn-esc")}</div>
  <div class="csn-pre"><div class="csn-precio sube">{_cn_pv}
    <ul><li>Las {_cn_tot} clases en vídeo</li><li>Las {_cn_tot} guías en PDF</li><li>El cuaderno para imprimir, con una página por número</li></ul>{_cn_btn}</div>
    <ol class="es-fechas sube">{"".join(f'<li><span class="es-cuando">{a}</span><b>{b}</b><span>{c}</span></li>' for a, b, c in _CN_PASOS)}</ol></div>
</div></section>
<section class="hoja" id="antes"><div class="in"><div class="entrada sube"><h2>Antes de reservar</h2><p>Lo que conviene saber, en una lista.</p></div>
  <dl class="csn-dl sube">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in _CN_FICHA)}</dl>
</div></section>
<section id="quien"><div class="in csn-yo"><div>{PF('foto-pelayo-consulta', 'Pelayo Fernández Cidón con pijama sanitario negro y fonendo, sonriendo con los brazos cruzados; al fondo, una camilla, un ordenador y un rack de pesas')}</div>
  <div class="sube"><div class="entrada"><h2>Quién lo da</h2></div><div class="prosa"><p>Soy Pelayo Fernández Cidón, médico internista y entrenador.</p><p>En el hospital veo a pacientes con enfermedad crónica y varias patologías a la vez. Fuera, entreno a gente con poco tiempo que quiere un plan claro. Este curso está en medio.</p></div>
    <ul class="marcas"><li>Especialista en Medicina Interna, colegiado n.º {COLEGIADO} en Madrid</li><li>Experto universitario en prescripción, metodología y bases del entrenamiento de fuerza</li><li>Máster y experto universitario en nutrición clínica</li><li>Más de 15 años entrenando fuerza</li></ul><p class="tf-nota"><a href="quien-soy.html">Mi trayectoria, entera</a></p></div>
</div></section>
<section class="hoja" id="preguntas"><div class="in"><div class="entrada sube"><h2>Preguntas</h2></div>
  <div class="faq sube">{"".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in _CN_FAQ)}</div>
  <p class="tf-nota sube" style="text-align:center;margin-top:1.6rem">Es formación. No sustituye a la consulta con tu médico.</p>
</div></section>
{_CN_JS}''',
  cta='<div class="cta"><a class="btn claro" href="#temario">Ver el temario</a><a class="enl" href="#clase">Una clase, por dentro</a></div>' + datos((str(_cn_tot), 'clases'), (str(_cn_tot), 'guías en PDF'), ('6', 'módulos')),
  cierre_t=('¿Te queda una duda?', 'Escríbeme y me la cuentas. Te respondo yo.'), fijo=_CN_FIJO, lado=_CN_LADO, padre=('programas.html', 'Programas'),
  extra=_CN_LD if CN_PUBLICA else '<meta name="robots" content="noindex">')
# Los botones de la cabecera y del cierre no llevan a «Pedir plaza», que es la asesoria (mismo cuidado que en curso.py)
_t = open(f'{SAL}/{CN}', encoding='utf-8').read(); assert _t.count('<section class="cierre">') == 1, 'curso45.py: ha cambiado el cierre'; _t = _t.replace('<section class="cierre">', '<section class="cierre">' + ilus('c45-mesa', 'csn-fondo'))
assert _t.count(_bt) == 1 and _t.count(_bc) == 1, 'curso45.py: ha cambiado el boton de la cabecera o el del cierre'
open(f'{SAL}/{CN}', 'w', encoding='utf-8').write(_t.replace(_bt, '<a class="btn peq claro" href="#preventa">Ver la preventa</a>').replace(_bc, f'<a class="btn claro" href="{ESCRIBE}">Escribirme</a></div></section>'))
if CN_PUBLICA:   # al encenderla entra sola en el mapa y en el buscador. Donde se enlaza (Programas, «Fuerza a partir de los 45», boletin) lo decide Pelayo al abrirla
    _ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8')); _ix.append({'t': 'Curso «Pasa la ITV»', 'u': CN, 'd': _CN_DES, 'k': 'curso medirse medirte casa 45 50 60 años numeros itv silla fuerza tension cintura analitica chequeo revision preventa', 'y': 'Página'})
    open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':'))); SEC_PAGS += [CN]
print('curso 45:', 'publico' if CN_PUBLICA else 'oculto', '·', _cn_tot, 'clases ·', 'nombre:', CN_NOMBRE or 'por elegir', '· precio:', CN_PRECIO or 'por decidir')
