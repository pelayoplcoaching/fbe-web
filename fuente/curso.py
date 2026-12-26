# ===== Curso para sanitarios (25/12/2026; rehecha esa misma noche): curso-sanitarios.html =====
# Encargo de Pelayo del 25/12/2026, 17:15: «Curso para sanitarios. Fuerza en el paciente crónico y polimedicado: temario y página de preventa,
# sin grabar hasta tener alumnos». OCULTA mientras CUR_PUBLICA sea False: noindex, sin enlaces, fuera del buscador y del mapa, con el aviso de borrador.
# No encender sin su OK (FBE_CURSO=1 solo cuando lo diga).
# Decidido por el (25/12/2026, 23:29, con la tarjeta de preguntas): 149 EUR en la preventa y 199 EUR despues, con IVA; 20 alumnos para grabarlo, y si no se
# llega no se cobra a nadie; un modulo al mes. Y NO a la lista de interesados en MailerLite, de momento: por eso la pagina no tiene «avisame».
# Lo que va con _cur_pp() es propuesta mia y le falta su OK: en el borrador sale con la etiqueta «por confirmar». Con FBE_CURSO=1 el generador se para si queda
# algo sin confirmar (CUR_CONFIRMADO) o sin reserva a la que llevar el boton (CUR_RESERVA).
# El temario (curso-temario.json) son los titulos y un objetivo de cada clase, sacados del material del curso, que NO esta en este repositorio (es de pago).
# Las seis diapositivas y las tres paginas de la guia que se ensenan son de la clase 5.1 (web-img/csn-*.webp): la tiene que leer el antes de abrir.
# Estilos al final de equi.css, prefijo csn-. Decisiones y pasos para abrir: doc del proyecto «claude/curso-sanitarios-estado.md».
CUR = 'curso-sanitarios.html'; CUR_PUBLICA = os.environ.get('FBE_CURSO') == '1'
CUR_PRECIO, CUR_DESPUES, CUR_MINIMO = 149, 199, 20
CUR_RESERVA = None       # direccion de la reserva cuando exista (Stripe, con su OK). Sin ella la pagina dice que todavia no esta abierta.
CUR_LIMITE = None        # fecha tope de la preventa, en texto («el 31 de marzo de 2027»). La decide Pelayo al abrirla.
CUR_CONFIRMADO = False   # True cuando Pelayo confirme lo que va con _cur_pp() y haya leido la clase 5.1
if CUR_PUBLICA and os.environ.get('FBE_CUR_PRUEBA') != '1': assert CUR_CONFIRMADO and CUR_RESERVA and CUR_LIMITE, 'curso.py: falta confirmar lo marcado, la reserva o la fecha tope'
_CUR_T = json.load(open('curso-temario.json', encoding='utf-8'))
_cur_n = sum(len(m['c']) for m in _CUR_T); _cur_meses = len(_CUR_T)
assert _cur_n == 41 and _cur_meses == 8, 'curso.py: el temario ya no son 41 clases en ocho modulos'
_cur_tot = _cur_n + 2    # mas la bienvenida y el cierre
def _cur_pp(t): return t if CUR_CONFIRMADO else f'{t} <em class="csn-pp">por confirmar</em>'
def _cur_num(k): return f'{_CUR_T[int(k[0]) - 1]["c"][int(k[2]) - 1][0]}'
_CUR_DES = f'Curso en línea para sanitarios: {_cur_tot} clases y {_cur_tot} guías para indicar fuerza a quien tiene varias enfermedades y toma varios fármacos. En preventa.'
_cur_borr = '' if CUR_PUBLICA else ('<section class="csn-borr"><div class="in"><div><b>Borrador. Solo la ve quien tiene el enlace.</b>'
    '<p>Antes de abrirla faltan cuatro cosas: leer la clase 5.1, que es la que se enseña; dar el visto bueno a lo marcado como «por confirmar»; poner la fecha tope; y montar la reserva.</p></div></div></section>')
# La cabecera: el temario, contado como las secciones de una ficha tecnica. Cada linea abre su modulo.
_CUR_FT = ('<nav class="csn-ft" aria-label="Temario del curso"><p><small>Si la fuerza tuviera ficha técnica</small><b>Ejercicio de fuerza</b></p><ol>'
    + ''.join(f'<li><a href="#modulo-{m["n"]}"><b>{m["ficha"]}</b><span>{m.get("corto") or m["t"]}</span></a></li>' for m in _CUR_T)
    + f'</ol><p class="csn-ft-pie">{_cur_tot} clases. 348 estudios citados.</p></nav>')
_CUR_VIS = [('Qué vas a saber', 'Cuatro cosas concretas.', 'Diapositiva «Al acabar esta clase vas a saber»: sospechar una sarcopenia sin aparatos, hacer la prueba de la silla sin los cinco fallos más comunes, leer el resultado con el corte y con la edad, y decidir qué se hace hoy con cada número'),
    ('Un caso', 'Inventado, con su lista de fármacos.', 'Diapositiva de un caso inventado: un hombre de 71 años que se apoya para levantarse, con los tres fármacos que toma y tres preguntas'),
    ('Qué hacer, paso a paso', 'En la consulta o en la planta.', 'Diapositiva «La prueba de la silla, en cuatro pasos»: silla firme y sin brazos, brazos cruzados en el pecho, cinco veces lo más rápido que pueda, y más de 15 segundos hace sospechar fuerza baja'),
    ('Los estudios', 'Con su letra pequeña debajo.', 'Diapositiva del estudio de Guralnik de 1995, «Cuatro años antes de perder la autonomía»: quién entró, qué se hizo, qué salió y un aviso de que es una asociación'),
    ('Cómo decirlo', 'Al paciente y a su familia.', 'Diapositiva «Cómo decirlo en la consulta», con una frase para antes de la prueba, otra si pasa de 15 segundos y otra para el hijo'),
    ('El test', 'Con cada respuesta razonada.', 'Diapositiva «Comprueba lo que sabes», con dos preguntas de tres opciones')]
def _cur_img(n, clase, alt): return ilus(n, clase).replace('alt=""', f'alt="{alt}"', 1)
_cur_vis = ''.join(f'<li{" class=\"si\"" if i == 1 else ""}><button type="button" aria-pressed="{"true" if i == 1 else "false"}"><b>{a}</b><span>{b}</span></button>'
    f'<a href="img/csn-clase-{i}.webp" aria-label="Ver grande la diapositiva: {a}">{_cur_img(f"csn-clase-{i}", "csn-lam", c)}</a></li>' for i, (a, b, c) in enumerate(_CUR_VIS, 1))
def _cur_mod(m):
    li = ''.join(f'<li><i>{m["n"]}.{k}</i><b>{a}</b><span>{b}</span></li>' for k, (a, b) in enumerate(m['c'], 1))
    return (f'<details class="csn-mod" id="modulo-{m["n"]}"{" open" if m["n"] == 1 else ""}><summary>{ilus("csn-mod-" + str(m["n"]), "csn-mini")}<i>{m["n"]}</i><span><small>{m["ficha"]}</small><b>{m["t"]}</b></span><em>{len(m["c"])} clases</em></summary>'
            f'<p>{m["d"]}</p><ol>{li}</ol></details>')
_CUR_EMP = [('Medicina de Familia o Interna', '1.5'), ('Enfermería', '4.4'), ('Fisioterapia', '6.3'), ('Farmacia', '3.1'), ('Residentes', '4.5')]
_cur_emp = ''.join(f'<li>{ilus(f"csn-rol-{i}", "csn-mini")}<span>{a}</span><a href="#modulo-{k[0]}"><i>{k}</i>{_cur_num(k)}</a></li>' for i, (a, k) in enumerate(_CUR_EMP, 1))
_CUR_SILLA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7.5 12.5v-9M16.5 12.5v-9M7.5 4.5h9M7.5 8.5h9M5.5 12.5h13v3h-13zM7 15.5v5.5M17 15.5v5.5"/></svg>'
_CUR_PASOS = [('El día que reservas', 'No pagas nada', 'Dejas tu tarjeta. Hasta el día del cobro puedes anular la reserva.'),
              (f'Con {CUR_MINIMO} alumnos', f'Se cobran {CUR_PRECIO} € y empiezo a grabar', 'Si no se llega, no se cobra a nadie.'),
              ('Cada mes', 'Sale un módulo', 'El primero, al mes de llegar. Cada clase, con su guía.'),
              ('A los ocho meses', 'Tienes el curso entero', 'Lo ves a tu ritmo, en orden o por donde más te sirva.')]
_CUR_FICHA = [('Duración', f'Unas 20 horas: {_cur_tot} clases de una media hora.'),
    ('Entrega', f'Un módulo al mes. El curso entero, ocho meses después de llegar a {CUR_MINIMO} alumnos.'),
    ('Fecha tope', f'Si {CUR_LIMITE} no hay {CUR_MINIMO} alumnos, las reservas se anulan solas.' if CUR_LIMITE else 'La verás aquí antes de reservar. <em class="csn-pp">por decidir</em>'),
    ('Precio', f'{CUR_PRECIO} € en la preventa. {CUR_DESPUES} € cuando esté grabado. Los dos, con el IVA incluido.'),
    ('Si te arrepientes', _cur_pp('Antes del cobro, anulas la reserva y ya está. Después, tienes 14 días desde que sale el primer módulo para pedir que te devuelva todo.')),
    ('Si no lo termino', _cur_pp('Te devuelvo la parte de los módulos que falten.')),
    ('Acceso', _cur_pp('Un año desde que sale el último módulo. Las guías en PDF son tuyas.')),
    ('Qué necesitas', _cur_pp('Un navegador. No hay que instalar nada.')),
    ('Certificado', _cur_pp('De aprovechamiento, con las horas, al aprobar el test final. No es un título oficial.')),
    ('Créditos', 'No lleva créditos de formación continuada.')]
_CUR_FAQ = [('¿Es solo para médicos?', 'No. Es para medicina, enfermería, fisioterapia y farmacia, también en la residencia. Da por sabida la parte clínica: no explica qué es una fibrilación auricular.'),
    ('¿Tengo que saber entrenar?', 'No. Se empieza por una silla, una pared y una goma.'),
    ('¿Cuánto tiempo me lleva?', 'Cada módulo tiene de cuatro a siete clases y sale uno al mes. Con una o dos clases por semana vas al día.'),
    ('¿Los pacientes son reales?', 'No. Los casos y sus cifras son inventados, para no usar datos de nadie.'),
    ('¿De dónde salen las cifras?', 'De 348 estudios, cada uno con su cita y su enlace. El 25 de diciembre de 2026 se comprobó en PubMed que ninguno estuviera retirado.'),
    ('¿Me sirve para decidir con un paciente concreto?', 'Te da criterios, cifras y frases. La valoración de cada paciente es tuya.'),
    ('¿Y si lo quiero para mi servicio?', f'<a href="{ESCRIBE}">Escríbeme</a> y me cuentas cuántos sois.')]
_cur_btn = (f'<a class="btn claro" href="{CUR_RESERVA}">Reservar mi plaza</a>' if CUR_RESERVA else '<p class="csn-aun">La reserva todavía no está abierta.</p>')
_CUR_JS = """<script>(function(){var D=document,V=D.getElementById('csn-vis');
if(V)V.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;[].forEach.call(V.children,function(l){var s=l.contains(b);l.classList.toggle('si',s);l.querySelector('button').setAttribute('aria-pressed',s?'true':'false')})});
function abre(){var d=/^#modulo-\\d$/.test(location.hash)&&D.querySelector(location.hash);if(d)d.open=true}
D.addEventListener('click',function(e){var a=e.target.closest('a[href^="#modulo-"]');if(a){var d=D.querySelector(a.getAttribute('href'));if(d)d.open=true}});
window.addEventListener('hashchange',abre);abre()})();</script>"""
_CUR_LD = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'Course', 'name': 'Fuerza en el paciente crónico y polimedicado', 'description': _CUR_DES, 'inLanguage': 'es', 'url': WEB + CUR,
    'provider': {'@type': 'Person', 'name': 'Pelayo Fernández Cidón', 'url': WEB + 'quien-soy.html'}, 'offers': {'@type': 'Offer', 'category': 'Paid', 'price': CUR_PRECIO, 'priceCurrency': 'EUR', 'availability': 'https://schema.org/PreOrder', 'url': WEB + CUR + '#preventa'},
    'hasCourseInstance': {'@type': 'CourseInstance', 'courseMode': 'Online', 'courseWorkload': 'PT20H'}}, ensure_ascii=False) + '</script>'
TAB_VENTA.add(CUR)
_CUR_FIJO = f'<a class="arriba" id="arriba" href="#contenido" aria-label="Volver arriba">{ico("sube")}</a>\n<div class="fijo" id="fijo"><a class="sec" href="#temario">Temario</a><a class="btn claro" href="#preventa">Ver la preventa</a></div>'
pagina(CUR, 'Curso para sanitarios', _CUR_DES, 'Fuerza en el paciente crónico y polimedicado.', 'Curso en línea para sanitarios: a quién indicar fuerza, cuánta, qué fármacos vigilar y cuándo esperar.', f'''
{_cur_borr}
<section id="clase"><div class="in"><div class="entrada sube"><h2>Una clase, por dentro</h2><p>Esta es la 5.1, «{_cur_num("5.1")}». Todas siguen el mismo orden, con 22 a 30 diapositivas.</p></div>
  <ol class="csn-vis sube" id="csn-vis">{_cur_vis}</ol>
  <div class="csn-guia sube"><div class="csn-hojas">{_cur_img("csn-guia-3", "csn-hoja", "Página de la guía con la tabla de qué se hace con cada número y las frases para la consulta")}{_cur_img("csn-guia-2", "csn-hoja", "Página de la guía con el resumen en un minuto y los objetivos")}{_cur_img("csn-guia-1", "csn-hoja", "Portada de la guía de estudio de la clase 5.1")}</div>
    <div><h3>Y su guía en PDF</h3><p>De 8 a 10 páginas por clase, para repasar o para tener a mano.</p><ul class="marcas"><li>El resumen, en un minuto</li><li>Tablas y plantillas para copiar en la historia</li><li>El caso y el test, con las respuestas razonadas</li><li>Las fuentes, con su enlace</li></ul></div></div>
</div></section>
<section class="hoja" id="temario"><div class="in"><div class="entrada sube"><h2>El temario</h2><p>Ocho módulos y {_cur_n} clases, más una de bienvenida y otra de cierre. Empiezas y acabas con el mismo test de diez preguntas.</p></div>
  <div class="csn-tem sube">{"".join(_cur_mod(m) for m in _CUR_T)}</div>
</div></section>
<section id="empieza"><div class="in csn-em2"><div class="entrada sube"><h2>¿Por dónde empiezas?</h2><p>Se puede ver en orden o ir directo a lo que más usas. Yo empezaría por aquí.</p></div>
  <ul class="csn-emp sube">{_cur_emp}</ul>
</div></section>
<section class="hoja" id="preventa"><div class="in"><div class="csn-ab"><div class="entrada sube"><h2>Cómo funciona la preventa</h2><p>Las {_cur_tot} clases ya están escritas. Se graban cuando haya {CUR_MINIMO} alumnos.</p></div>{ilus("csn-preventa", "csn-esc")}</div>
  <div class="csn-pre"><div class="csn-precio sube"><p class="csn-pv"><small>Precio de preventa</small><b>{CUR_PRECIO} €</b><span>IVA incluido. Cuando esté grabado, {CUR_DESPUES} €.</span></p>
    <ul><li>Las {_cur_tot} clases en vídeo</li><li>Las {_cur_tot} guías en PDF</li><li>El test de entrada y el de salida</li></ul>
    <div class="csn-sillas" role="img" aria-label="{CUR_MINIMO} sillas por ocupar">{_CUR_SILLA * CUR_MINIMO}</div><p class="csn-sp">Con las {CUR_MINIMO} sillas ocupadas, empiezo a grabar.</p>{_cur_btn}</div>
    <div>{ilus("csn-grabar", "csn-esc csn-gr")}<ol class="es-fechas sube">{"".join(f'<li><span class="es-cuando">{a}</span><b>{b}</b><span>{c}</span></li>' for a, b, c in _CUR_PASOS)}</ol></div></div>
</div></section>
<section id="antes"><div class="in"><div class="entrada sube"><h2>Antes de reservar</h2><p>Lo que conviene saber, en una lista.</p></div>
  <div class="csn-an"><dl class="csn-dl sube">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in _CUR_FICHA)}</dl>{ilus("csn-reserva", "csn-esc")}</div>
</div></section>
<section class="hoja" id="quien"><div class="in csn-yo"><div>{PF('foto-pelayo-consulta', 'Pelayo Fernández Cidón con pijama sanitario negro y fonendo, sonriendo con los brazos cruzados; al fondo, una camilla, un ordenador y un rack de pesas')}</div>
  <div class="sube"><div class="entrada"><h2>Quién lo da</h2></div><div class="prosa"><p>Soy Pelayo Fernández Cidón, médico internista y entrenador.</p><p>Trabajo en un hospital de alta complejidad, con pacientes con enfermedad crónica, varias patologías a la vez, dolor persistente y limitación funcional. Ahí aprendí algo que no viene en los libros: todo el mundo sabe que el ejercicio es bueno, pero casi nunca se prescribe bien. Y la fuerza, menos todavía, sobre todo en quien ya tiene una enfermedad.</p></div>
    <ul class="marcas"><li>Especialista en Medicina Interna, colegiado n.º {COLEGIADO} en Madrid. Planta y consultas externas</li><li>Experto universitario en prescripción, metodología y bases del entrenamiento de fuerza</li><li>Máster y experto universitario en nutrición clínica</li><li>Más de 15 años entrenando fuerza</li></ul><p class="tf-nota"><a href="quien-soy.html">Mi trayectoria, entera</a></p></div>
</div></section>
<section id="preguntas"><div class="in"><div class="entrada sube"><h2>Preguntas</h2></div>
  <div class="faq sube">{"".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in _CUR_FAQ)}</div>
  <p class="tf-nota sube" style="text-align:center;margin-top:1.6rem">Formación para profesionales sanitarios. No es consejo médico para pacientes.</p>
</div></section>
{_CUR_JS}''',
  cta='<div class="cta"><a class="btn claro" href="#preventa">Ver la preventa</a><a class="enl" href="#clase">Una clase, por dentro</a></div>' + datos((str(_cur_tot), 'clases'), (str(_cur_tot), 'guías en PDF'), (f'{CUR_PRECIO} €', 'en preventa')),
  cierre_t=('¿Lo quieres para tu servicio?', 'Escríbeme con cuántos sois y qué necesitáis. Te respondo yo.'), fijo=_CUR_FIJO, lado=_CUR_FT, padre=('profesionales.html', 'Profesionales'),
  extra=_CUR_LD if CUR_PUBLICA else '<meta name="robots" content="noindex">')
# Sus botones: el de arriba y el del cierre llevaban a «Pedir plaza», que es la asesoria (a Pelayo le paso en FBE Esencial: se confundio con la reserva).
_t = open(f'{SAL}/{CUR}', encoding='utf-8').read(); assert _t.count('<section class="cierre">') == 1, 'curso.py: ha cambiado el cierre'; _t = _t.replace('<section class="cierre">', '<section class="cierre">' + ilus('csn-servicio', 'csn-fondo'))
_bt = f'<a class="btn peq claro" href="{FORM}">Pedir plaza</a>'; _bc = f'<a class="btn claro" href="{FORM}">Pedir plaza</a></div></section>'
assert _t.count(_bt) == 1 and _t.count(_bc) == 1, 'curso.py: ha cambiado el boton de la cabecera o el del cierre'
open(f'{SAL}/{CUR}', 'w', encoding='utf-8').write(_t.replace(_bt, '<a class="btn peq claro" href="#preventa">Ver la preventa</a>').replace(_bc, f'<a class="btn claro" href="{ESCRIBE}">Escribirme</a></div></section>'))
if CUR_PUBLICA:   # al encenderla entra sola en el mapa, en el buscador y en la pagina para profesionales
    _ix = json.load(open(f'{SAL}/buscar.json', encoding='utf-8')); _ix.append({'t': 'Curso para sanitarios', 'u': CUR, 'd': _CUR_DES, 'k': 'curso formacion sanitarios medicos enfermeria fisioterapia farmacia residentes fuerza cronico polimedicado preventa', 'y': 'Página'})
    open(f'{SAL}/buscar.json', 'w', encoding='utf-8').write(json.dumps(_ix, ensure_ascii=False, separators=(',', ':'))); SEC_PAGS += [CUR]
    _parchea('profesionales.html', '<a href="#charlas">Charlas y formación</a></nav>', f'<a href="#charlas">Charlas y formación</a><a href="{CUR}">Curso</a></nav>')
    _parchea('profesionales.html', '<b>Entrevistas y formación</b><a href="medios.html">', f'<b>Entrevistas y formación</b><a href="{CUR}">Curso para sanitarios</a><a href="medios.html">')
print('curso:', 'publico' if CUR_PUBLICA else 'oculto', '·', _cur_tot, 'clases ·', 'confirmado' if CUR_CONFIRMADO else 'por confirmar', '· reserva:', CUR_RESERVA or 'sin montar', '· fecha tope:', CUR_LIMITE or 'por decidir')
