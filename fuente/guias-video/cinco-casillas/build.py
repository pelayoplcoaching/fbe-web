#!/usr/bin/env python3
"""Guía del vídeo del 10/1/2027, «Las cinco casillas a los 50».
python3 build.py -> salida/guia-las-cinco-casillas-a-los-50.html y .pdf
Las imágenes son opcionales: si existe img/<nombre>.(png|jpg|webp) se coloca; si no, el hueco se cierra solo."""
import asyncio, base64, io, os, sys
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(AQUI + '/../../..') + '/'
SAL = os.path.join(os.path.dirname(AQUI), 'salida'); NOMBRE = 'guia-las-cinco-casillas-a-los-50'
LOBO = open(AQUI + '/lobo.txt').read()
SVG = f'<svg viewBox="150 82 954 1092" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="{LOBO}"/></svg>'
TOTAL = 11

def ilu(nombre, ancho=900, cls='ilu'):
    for ext in ('png', 'jpg', 'jpeg', 'webp'):
        r = f'{AQUI}/img/{nombre}.{ext}'
        if os.path.exists(r):
            im = Image.open(r).convert('RGB'); im.thumbnail((ancho, ancho)); b = io.BytesIO(); im.save(b, 'JPEG', quality=86)
            return f'<img class="{cls}" src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}" alt="">'
    return ''

def con_ilu(html, nombre, g=False, ancho=''):
    i = ilu(nombre)
    est = f' style="grid-template-columns:1fr {ancho}"' if ancho else ''
    return f'<div class="con-ilu{" g" if g else ""}"{est}><div>{html}</div>{i}</div>' if i else html

def mini(nombre, html):
    i = ilu(nombre, 400, 'm')
    return f'<div class="mini{"" if i else " sin"}">{i}<div>{html}</div></div>'

def pie(n, titulo):
    return f'<div class="pie"><span class="m">{SVG}Fuerza Basada en Evidencia</span><span class="t">{titulo}</span><b>{n}/{TOTAL}</b></div>'

def pagina(n, num, etiqueta, h1, sub, cuerpo, frase, corto, cls=''):
    fant = f'<span class="fant">{num}</span>' if num else ''
    et = (f'<b>{num}</b>' if num else '') + etiqueta
    fr = f'<div class="frase"><span>En una frase</span><p>{frase}</p></div>' if frase else ''
    return f'''<div class="pag {cls}"><div class="raya"><i style="width:{round(100 * n / TOTAL)}%"></i></div>
<div class="cab">{fant}<p class="et">{et}</p><h1>{h1}</h1><p class="sub">{sub}</p></div>
{cuerpo}{fr}{pie(n, corto)}</div>'''

def marca(texto, nota=''):
    return f'<div class="marca-c"><span class="cb g ok"></span><div><b class="t">Cuándo marcas la casilla</b><p>{texto}</p>{f"<p class=n>{nota}</p>" if nota else ""}</div></div>'

DOI = lambda d: f'<a href="https://doi.org/{d}">doi: {d}</a>'
YT_SILLA = 'https://youtu.be/EmNY6KhbAUg?t=38'
YT_40 = 'https://youtu.be/O8E-sm07riQ'
YT_2D = 'https://youtu.be/HsOL8cev4d4'
WEB = 'https://fuerzabasadaenevidencia.com/'

# ---------------------------------------------------------------- 1 · portada
FICHAS = [('Casilla 1', 'Una pierna', 'Diez segundos sin agarrarte'), ('Casilla 2', 'La silla', 'Cinco veces, sin manos'), ('Casilla 3', 'El suelo', 'Diez puntos menos los apoyos'), ('Casilla 4', 'El paso', 'Diez minutos a paso ligero'), ('Casilla 5', 'La mano', 'Con dinamómetro')]
fichas = ''.join(f'<div class="ficha{" q5" if k == 4 else ""}"><small>{a}</small><span class="cb{"" if k == 4 else " ok"}"></span>{"<em>¿LAS 5?</em>" if k == 4 else ""}<b>{b}</b><span class="q">{c}</span></div>' for k, (a, b, c) in enumerate(FICHAS))
INDICE = [('01', 'Por qué estas cinco', 2), ('02', 'Tu hoja de las cinco casillas', 3), ('03', 'Casilla 1: diez segundos a una pierna', 4), ('04', 'Casilla 2: la silla', 5), ('05', 'Casilla 3: el suelo, con su tabla de puntos', 6), ('06', 'Casillas 4 y 5: el paso y la mano', 7), ('07', 'Si te falta alguna, por dónde empezar', 8), ('08', 'La parte de médico', 9)]
P1 = f'''<div class="pag portada"><div class="arr"><span class="mar">{SVG}Fuerza Basada en Evidencia</span><span class="gratis">Guía gratuita</span></div>
<div class="fichas">{fichas}</div>
<p class="ante">Guía del vídeo · La hoja de las cinco casillas y la tabla para puntuar el suelo</p>
<h1>Las cinco casillas a los 50</h1>
<p class="sub">Cumples cincuenta, las analíticas salen bien y aun así no sabes si vas bien o si ya vas tarde. Cinco pruebas, cuatro en casa y una con aparato: cómo se hace cada una, cuándo se marca la casilla, qué estudio hay detrás y qué hacer si te falta alguna.</p>
<div class="indice"><p>Dentro de esta guía · {TOTAL} páginas</p><ol>{''.join(f'<li><b>{a}</b>{b}<i>pág. {c}</i></li>' for a, b, c in INDICE)}</ol></div>
<p class="meta">Pelayo Fernández Cidón · médico internista y prescriptor de ejercicio físico · Evidencia comprobada en PubMed, diciembre de 2026</p>
<div class="pie"><span class="m">{SVG}Fuerza Basada en Evidencia</span><span></span><b>1/{TOTAL}</b></div></div>'''

# ---------------------------------------------------------------- 2 · por qué estas cinco
dato = f'''<div class="tj noche"><div class="dato"><div><p class="cifra">2.766</p><p class="de">británicos de 53 años, nacidos la misma semana de marzo de 1946 · 13 años de seguimiento</p></div>
<div><span class="ante">El estudio</span><h3>Una enfermera fue a su casa y les midió tres cosas</h3><p>La fuerza de la mano, levantarse de una silla y aguantar a una pierna. Trece años después, la quinta parte con peores resultados tenía entre tres y cuatro veces más riesgo de haber muerto que la quinta parte con mejores resultados. Y eso con el tabaco, el peso, la actividad física y las enfermedades ya descontados.</p></div></div></div>'''
itv = mini('itv', '<span class="ante">Para entenderlo</span><h3>Es como la ITV del coche</h3>') + '<p style="margin-top:6px">La ITV no te dice cuántos kilómetros le quedan al motor. Te dice qué conviene revisar antes de que te deje tirado en la autovía.</p>'
P2 = pagina(2, '01', 'El estudio de los cincuenta y tres', 'Por qué estas cinco', 'Tres gestos de andar por casa, medidos a los 53 años, y lo que pasó trece años después.', f'''
{dato}
<div class="dos"><div class="tj borde">{itv}</div>
<div class="tj borde m"><span class="ante">Ojo al verbo</span><h3>Se asocia</h3><p>Si marcas las cinco, tienes a favor las señales que se asocian con envejecer bien. Garantía no hay, y no te la voy a prometer.</p></div></div>
<div class="tj"><span class="ante">Las cinco, de un vistazo</span>
<table><thead><tr><th style="width:34mm">Casilla</th><th>La marcas si…</th><th style="width:66mm">De dónde sale</th></tr></thead><tbody>
<tr><td><div class="fila"><span class="num">1</span><b>Una pierna</b></div></td><td>aguantas diez segundos sin agarrarte y sin volver a apoyar el pie</td><td><span class="n">Estudio de una clínica de Río de Janeiro: 1.702 personas de 51 a 75 años</span></td></tr>
<tr><td><div class="fila"><span class="num">2</span><b>La silla</b></div></td><td>te levantas cinco veces, sin manos, en menos de quince segundos</td><td><span class="n">Corte del consenso europeo de sarcopenia, pensado para personas mayores</span></td></tr>
<tr><td><div class="fila"><span class="num">3</span><b>El suelo</b></div></td><td>sacas ocho puntos o más de diez</td><td><span class="n">La prueba es de los estudios de Río. El umbral de ocho es criterio mío</span></td></tr>
<tr><td><div class="fila"><span class="num">4</span><b>El paso</b></div></td><td>aguantas diez minutos seguidos a paso ligero</td><td><span class="n">El estudio preguntó por el paso habitual. Los diez minutos son criterio mío</span></td></tr>
<tr><td><div class="fila"><span class="num">5</span><b>La mano</b></div></td><td>con dinamómetro, llegas a 27 kilos si eres hombre o a 16 si eres mujer</td><td><span class="n">Señal de alarma del consenso europeo, pensada también para personas mayores</span></td></tr>
</tbody></table></div>''', 'La ITV no te dice cuántos kilómetros le quedan al motor. Te dice qué conviene revisar.', 'Por qué estas cinco')

# ---------------------------------------------------------------- 3 · la hoja
def fila_hoja(n, nombre, como, unidad, nota='', img=''):
    res = f'<span class="res"><span class="hueco c"></span> {unidad}</span>'
    return f'<tr><td><div class="fila"><span class="num">{n}</span>{ilu(img, 300, 'th') if img else ''}<div><b>{nombre}</b><span class="n">{como}</span>{f"<span class=n><i>{nota}</i></span>" if nota else ""}</div></div></td><td class="c">{res}<span class="cb g"></span></td><td class="c c2">{res}<span class="cb g"></span></td></tr>'
hoja = f'''<div class="tj"><table class="hoja"><thead><tr><th>Casilla y cuándo se marca</th><th style="text-align:center">Hoy<br><span class="hueco c"></span> / <span class="hueco c"></span> / <span class="hueco c"></span></th><th style="text-align:center">Dentro de 12 semanas<br><span class="hueco c"></span> / <span class="hueco c"></span> / <span class="hueco c"></span></th></tr></thead><tbody>
{fila_hoja(1, 'Una pierna', 'Diez segundos sin agarrarte y sin volver a apoyar el pie', 'segundos', img='casilla-1-pierna')}
{fila_hoja(2, 'La silla', 'Cinco veces, sin manos, en menos de quince segundos', 'segundos', img='casilla-2-silla')}
{fila_hoja(3, 'El suelo', 'Ocho puntos o más. La tabla está en la página 6', 'de 10 puntos', 'Con prótesis o con una rodilla que duele, en blanco', img='casilla-3-suelo')}
{fila_hoja(4, 'El paso', 'Diez minutos seguidos a paso ligero', 'minutos', img='casilla-4-paso')}
{fila_hoja(5, 'La mano', '27 kilos o más en hombres, 16 o más en mujeres', 'kilos', 'Sin dinamómetro, en blanco', img='casilla-5-mano')}
<tr class="tot"><td>Casillas marcadas</td><td class="c"><span class="hueco c"></span> de 5</td><td class="c c2"><span class="hueco c"></span> de 5</td></tr>
</tbody></table></div>'''
P3 = pagina(3, '02', 'Para apuntar', 'Tu hoja de las cinco casillas', 'Hoy y dentro de doce semanas. Apunta el resultado y marca la casilla si la pasas.', f'''
{hoja}
<div class="tres">
<div class="tj borde r"><span class="ante">Antes de empezar</span><p>Estas pruebas no se hacen con mareo, con dolor o después de una caída reciente. La parte de médico está en la página 9.</p></div>
<div class="tj borde"><span class="ante">Si una se queda en blanco</span><p>No pasa nada: es por donde empiezas. Qué hacer con cada una, en la página 8.</p></div>
<div class="tj borde m"><span class="ante">Las doce semanas</span><p>Pon hoy la fecha de la segunda columna en el calendario. Ese día repites las pruebas y vuelves a esta hoja.</p></div>
</div>''', 'Una casilla en blanco es lo primero que te toca entrenar.', 'Tu hoja de las cinco casillas')

# ---------------------------------------------------------------- 4 · una pierna
pasos1 = '''<span class="ante">Cómo se hace</span><ol class="pasos">
<li>De pie, descalzo y cerca de una pared.</li>
<li>Levanta un pie y apoya el empeine en la pantorrilla de la otra pierna.</li>
<li>Deja los brazos pegados al cuerpo y mira al frente, a un punto fijo.</li>
<li>Aguanta diez segundos sin agarrarte y sin volver a apoyar el pie.</li></ol>
<p class="n" style="margin-top:7px">En el estudio se daban hasta tres intentos, con el pie que cada persona eligiera.</p>'''
P4 = pagina(4, '03', 'Casilla uno', 'Diez segundos a una pierna', '¿Tú te pones los calcetines de pie o sentado en la cama?', f'''
<div class="tj">{con_ilu(pasos1, 'escena-pierna', True)}</div>
{marca('Si aguantas los diez segundos.')}
<div class="tj borde m"><span class="ante">El estudio</span><div class="chips"><span class="chip">Una clínica de Río de Janeiro</span><span class="chip">1.702 personas de 51 a 75 años</span><span class="chip">7 años</span></div>
<h3>Una de cada cinco no llegó a los diez segundos</h3><p>En los siete años siguientes murió más del 17 % de los que no pudieron. De los que sí pudieron, menos del 5 %.</p></div>
<div class="dos"><div class="tj borde"><span class="ante">Con su letra pequeña</span><p>Esa diferencia está sin ajustar. Al tener en cuenta la edad, el sexo, el peso y las enfermedades, se quedó en algo menos del doble de riesgo. Y todos venían de una sola clínica.</p></div>
<div class="tj borde v"><span class="ante">Mi criterio</span><p>Aguantar a una pierna es un aviso de cómo andan tu equilibrio y tu fuerza, y poco más.</p><p class="n">Si no has llegado, tranquilo: el equilibrio se entrena. Cómo, en la página 8.</p></div></div>''', 'Ojo al verbo: se asocia.', 'Diez segundos a una pierna')

# ---------------------------------------------------------------- 5 · la silla
pasos2 = '''<span class="ante">Cómo se hace</span><ol class="pasos">
<li>Una silla sin brazos, pegada a la pared.</li>
<li>Brazos cruzados sobre el pecho.</li>
<li>Te levantas y te sientas cinco veces, lo más rápido que puedas con seguridad.</li>
<li>Cronómetro del móvil: desde el primer impulso hasta que quedas de pie la quinta vez.</li></ol>'''
P5 = pagina(5, '04', 'Casilla dos', 'La silla', '¿De verdad levantarte de una silla dice algo de cómo vas a envejecer?', f'''
<div class="tj">{con_ilu(pasos2, 'escena-silla', True)}</div>
{marca('Si lo haces sin manos y en menos de quince segundos.')}
<div class="tj borde m"><span class="ante">De dónde sale el corte</span><div class="chips"><span class="chip">Consenso europeo de sarcopenia</span><span class="chip">Pensado para personas mayores</span></div>
<h3>Pasar de quince segundos es la señal de fuerza baja</h3><p>Es el corte del consenso europeo de sarcopenia, es decir, de pérdida de fuerza y masa muscular. Era, además, una de las tres pruebas de los británicos de 53 años.</p></div>
<div class="dos"><div class="tj borde v"><span class="ante">Mi criterio</span><p>Ese corte está pensado para personas mayores, así que a los cincuenta es un mínimo.</p></div>
<div class="tj borde"><span class="ante">Paso a paso</span><p>La tienes en vídeo en <a href="{YT_SILLA}">«Más de 60: 4 ejercicios de fuerza para hacer en casa»</a> (minuto 0:38).</p><p class="n">Y con cronómetro en la web: <a href="{WEB}test-silla.html">fuerzabasadaenevidencia.com/test-silla.html</a></p></div></div>''', 'A los cincuenta, quince segundos es un mínimo.', 'La silla')

# ---------------------------------------------------------------- 6 · el suelo
pasos3 = '''<span class="ante">Cómo se hace</span><ol class="pasos">
<li>Descalzo, en un suelo que no resbale y con sitio alrededor.</li>
<li>Siéntate y vuelve a ponerte de pie, sin prisa y con los menos apoyos que puedas.</li>
<li>Puedes cruzar las piernas. La velocidad no puntúa.</li></ol>'''
tabla3 = '''<div class="tj"><span class="ante">La tabla para puntuarla</span><h3>Empiezas con diez puntos: cinco para sentarte y cinco para levantarte</h3>
<table><thead><tr><th>Cada vez que apoyas…</th><th style="width:30mm">Resta</th></tr></thead><tbody>
<tr><td>Una mano</td><td><span class="resta">1 punto</span></td></tr>
<tr><td>Un antebrazo</td><td><span class="resta">1 punto</span></td></tr>
<tr><td>Una rodilla</td><td><span class="resta">1 punto</span></td></tr>
<tr><td>El lado de la pierna</td><td><span class="resta">1 punto</span></td></tr>
<tr><td>Una mano sobre tu propia rodilla</td><td><span class="resta">1 punto</span></td></tr>
<tr><td>Y si te tambaleas</td><td><span class="resta">medio punto</span></td></tr>
</tbody></table>
<p class="n" style="margin-top:6px">Cada apoyo cuenta: dos manos son dos puntos. Si para sentarte o para levantarte necesitas agarrarte a un mueble o a alguien, esa mitad vale cero. Puedes repetir: cuenta tu mejor intento.</p></div>'''
cuenta = '''<div class="tj suave"><span class="ante">Tu cuenta</span><p style="font-size:10.4pt;font-weight:700">Sentarme: 5 − <span class="hueco c"></span> = <span class="hueco c"></span> &nbsp;·&nbsp; Levantarme: 5 − <span class="hueco c"></span> = <span class="hueco c"></span> &nbsp;·&nbsp; Total: <span class="hueco c"></span> de 10</p>
<p class="n">Un ejemplo: te sientas sin apoyar nada (5) y para levantarte necesitas las dos manos y una rodilla (5 − 3 = 2). Total: 7.</p></div>'''
P6 = pagina(6, '05', 'Casilla tres', 'El suelo', 'Sentarte en el suelo y volver a ponerte de pie, con los menos apoyos que puedas.', f'''
<div class="tj">{con_ilu(pasos3, 'escena-suelo', ancho='36mm')}</div>
{tabla3}{cuenta}
{marca('Con ocho puntos o más.', 'Mi criterio. El primer estudio de esta prueba usó el grupo de 8 a 10 puntos como referencia.')}
<div class="dos"><div class="tj borde m"><span class="ante">El estudio</span><div class="chips"><span class="chip">La misma clínica de Río</span><span class="chip">4.282 adultos de 46 a 75 años</span><span class="chip">12 años</span></div>
<p>De los que sacaron un diez murió menos del 4 %. De los que sacaron cuatro puntos o menos, el 42 %. Con los ajustes, ese grupo tenía casi cuatro veces más riesgo de muerte por causas naturales.</p></div>
<div class="tj borde r"><span class="ante">«Yo con mi rodilla eso no lo hago»</span><p>Pues no lo hagas. Con una prótesis o con una rodilla que duele, esta casilla se queda en blanco y no significa nada.</p></div></div>''', 'Empiezas con diez puntos y cada apoyo resta uno.', 'El suelo', 'densa')

# ---------------------------------------------------------------- 7 · el paso y la mano
paso = f'''<span class="ante">Casilla cuatro · El paso</span><h3>¿Tu paso habitual es lento, normal o ligero?</h3>
<div class="chips"><span class="chip">Reino Unido</span><span class="chip">Más de 400.000 adultos sin cáncer ni enfermedad cardiovascular</span><span class="chip">6 años</span></div>
<p>Eso les preguntaron. Seis años después, los de paso lento tenían entre un 30 % más y el doble de riesgo de haber muerto que los de paso ligero.</p>
<p class="n">Con su letra pequeña: el paso lo decía cada persona, nadie les puso un cronómetro.</p>'''
mano = f'''<span class="ante">Casilla cinco · La mano</span><h3>La fuerza de la mano, o fuerza de agarre</h3>
<div class="chips"><span class="chip">17 países</span><span class="chip">Casi 140.000 adultos de 35 a 70 años</span><span class="chip">4 años</span></div>
<p>Se mide con un dinamómetro: un aparato que aprietas con la mano y te da los kilos. Por cada cinco kilos menos de agarre, el riesgo de morir en los cuatro años siguientes era un 16 % mayor. La mano predecía la mortalidad mejor que la tensión sistólica, es decir, la alta.</p>'''
P7 = pagina(7, '06', 'Casillas cuatro y cinco', 'El paso y la mano', '«Pelayo, yo camino todos los días, ¿eso no cuenta?» Claro que cuenta.', f'''
<div class="tj borde m">{con_ilu(paso, 'escena-paso')}</div>
{marca('Si aguantas diez minutos seguidos a paso ligero, el de quien ve que se le escapa el autobús.', 'Mi criterio. El estudio solo preguntó por el paso habitual: no hay una prueba de diez minutos.')}
<div class="tj borde m">{con_ilu(mano, 'escena-mano')}</div>
<div class="tj"><span class="ante">La señal de alarma del consenso europeo, pensada también para personas mayores</span>
<table><thead><tr><th></th><th>Señal de alarma</th><th>Marcas la casilla con…</th></tr></thead><tbody>
<tr><td><b>Hombres</b></td><td>Menos de 27 kilos</td><td><b>27 kilos o más</b></td></tr>
<tr><td><b>Mujeres</b></td><td>Menos de 16 kilos</td><td><b>16 kilos o más</b></td></tr></tbody></table>
<p class="n" style="margin-top:6px">Si no tienes un dinamómetro a mano, deja la casilla en blanco. No vale marcarla porque abres bien los botes de garbanzos.</p></div>''', 'Cuatro casillas las mides hoy en casa y una necesita un aparato.', 'El paso y la mano')

# ---------------------------------------------------------------- 8 · si te falta alguna
P8 = pagina(8, '07', 'Si te falta alguna', 'Por dónde empezar', 'No vas tarde. Aquí pasamos de asociaciones a ensayos, es decir, estudios donde un grupo entrena y otro no.', f'''
<div class="dos">
<div class="tj">{mini('casilla-2-silla', '<span class="ante">La silla</span><h3>Mejora con fuerza</h3>')}<p style="margin-top:6px">Una revisión juntó 121 ensayos y casi 7.000 personas mayores. Entrenar fuerza mejoró de forma clara el gesto de levantarse de una silla.</p></div>
<div class="tj">{mini('equilibrio', '<span class="ante">Una pierna</span><h3>El equilibrio se entrena</h3>')}<p style="margin-top:6px">En 23 ensayos con mayores de 65, lo que mejor funcionó fueron tres sesiones semanales durante unas doce semanas.</p></div>
</div><div class="dos" style="grid-template-columns:1.45fr 1fr">
<div class="tj">{mini('suelo-practica', '<span class="ante">El suelo</span><h3>Se aprende practicándolo</h3>')}<p style="margin-top:6px">En un ensayo pequeño, también con mayores, tres de cada cuatro ya se levantaban solos desde tumbados, con una silla al lado. Tras cinco sesiones de práctica se levantaban todos. De los que solo vieron un vídeo, los mismos dos de cada tres que al empezar.</p></div>
<div class="tj">{mini('agarre-cargas', '<span class="ante">La mano</span><h3>En los ensayos, mejora poco</h3>')}<p style="margin-top:6px">Mi criterio: en vez de comprarte una pinza, entrena fuerza con cargas que tengas que sujetar.</p></div>
</div>
<div class="tj borde"><span class="ante">Con una letra pequeña importante</span><p>Casi todos estos ensayos son en mayores de sesenta. El dato para los cincuenta no lo tengo, y prefiero decírtelo.</p></div>
<div class="tj noche"><span class="ante">Y aquí te bajo las expectativas</span><h3>Nadie ha demostrado que marcar una casilla que hoy no marcas te alargue la vida</h3><p class="n">Los autores del estudio británico y los del estudio de la mano lo dicen ellos mismos: está por comprobar.</p></div>
<div class="tj borde v">{con_ilu('<span class="ante">Con mis atletas de cincuenta y tantos</span><h3>Dos días de fuerza a la semana, y a las doce semanas repetimos las pruebas</h3><p>Es por donde empiezo con los que fallan el suelo o la pierna. Cómo montar esos dos días: <a href="' + YT_2D + '">el vídeo de la rutina de dos días</a> y su guía, en <a href="' + WEB + 'dosdias">fuerzabasadaenevidencia.com/dosdias</a>.</p>', 'dos-dias')}</div>''', 'No vas tarde.', 'Por dónde empezar')

# ---------------------------------------------------------------- 9 · la parte de médico
no_hagas = '''<span class="ante" style="color:var(--rojo)">Estas pruebas no se hacen…</span><div class="rojo-l"><div>Con mareo</div><div>Con dolor</div><div>Después de una caída reciente</div></div>'''
consulta = '''<span class="ante" style="color:var(--rojo)">Tres cosas que se consultan antes de entrenar por tu cuenta</span><div class="lista-n">
<div><i>1</i><span>Perder fuerza de forma rápida<small>En pocas semanas.</small></span></div>
<div><i>2</i><span>Caerte sin un motivo claro</span></div>
<div><i>3</i><span>Dejar de poder hacer algo que hace seis meses hacías sin pensar</span></div></div>'''
P9 = pagina(9, '08', 'La parte de médico', 'Cuándo no hacerlas y cuándo consultar', 'Para leerla con calma, antes de la primera prueba.', f'''
<div class="tj borde r">{no_hagas}</div>
<div class="tj borde r">{con_ilu(consulta, 'medico')}</div>
<div class="tj"><span class="ante">Para hacerlas con seguridad</span>
<table><tbody>
<tr><td style="width:32mm"><b>Una pierna</b></td><td>Cerca de una pared, por si tienes que agarrarte.</td></tr>
<tr><td><b>La silla</b></td><td>Pegada a la pared, para que no se mueva. Lo más rápido que puedas con seguridad.</td></tr>
<tr><td><b>El suelo</b></td><td>Sin prisa. Con una prótesis o con una rodilla que duele, no se hace: la casilla se queda en blanco.</td></tr>
<tr><td><b>El paso y la mano</b></td><td>Lo mismo que las demás: con mareo o con dolor, otro día.</td></tr>
</tbody></table></div>
<p class="n" style="font-size:7.8pt;color:var(--gris)">Información general, no una valoración individual. Si tienes una enfermedad o tomas medicación, coméntalo con tu médico.</p>''', 'Con mareo, con dolor o después de una caída reciente, estas pruebas no se hacen.', 'La parte de médico')

# ---------------------------------------------------------------- 10 · referencias
REFS = [
 ('Cooper R, Strand BH, Hardy R, Patel KV, Kuh D. Physical capability in mid-life and survival over 13 years of follow-up: British birth cohort study. BMJ. 2014;348:g2219.', '10.1136/bmj.g2219', 'Cohorte. 2.766 británicos nacidos en marzo de 1946, medidos a los 53 en casa por enfermeras (agarre, levantarse de la silla y equilibrio a una pierna) y seguidos hasta los 66. 177 muertes. Quinta parte peor frente a la mejor en la puntuación conjunta: HR 3,68 (IC 95 % 2,03 a 6,68) con todos los ajustes.'),
 ('Araujo CG, de Souza e Silva CG, Laukkanen JA, et al. Successful 10-second one-legged stance performance predicts survival in middle-aged and older individuals. Br J Sports Med. 2022;56(17):975-80.', '10.1136/bjsports-2021-105360', 'Cohorte de una sola clínica. 1.702 personas de 51 a 75 años (68 % hombres). El 20,4 % no completó los diez segundos. Mediana de 7 años: murió el 17,5 % frente al 4,6 %. HR ajustada 1,84 (1,23 a 2,78).'),
 ('Cruz-Jentoft AJ, Bahat G, Bauer J, et al. Sarcopenia: revised European consensus on definition and diagnosis. Age Ageing. 2019;48(1):16-31.', '10.1093/ageing/afy169', 'Consenso de expertos (EWGSOP2), pensado para personas mayores. Cortes de fuerza baja: más de 15 segundos en cinco levantadas; agarre menor de 27 kg en hombres y de 16 kg en mujeres.'),
 ('Brito LB, Ricardo DR, Araújo DS, et al. Ability to sit and rise from the floor as a predictor of all-cause mortality. Eur J Prev Cardiol. 2014;21(7):892-8.', '10.1177/2047487312471759', 'Cohorte. 2.002 adultos de 51 a 80 años. Prueba de 0 a 10, un punto menos por apoyo; el grupo de 8 a 10 puntos, de referencia. 6,3 años, 159 muertes. Cada punto más, un 21 % mejor supervivencia.'),
 ('Araújo CGS, de Souza e Silva CG, Myers J, et al. Sitting-rising test scores predict natural and cardiovascular causes of deaths in middle-aged and older men and women. Eur J Prev Cardiol. 2026;33(12):2170-8.', '10.1093/eurjpc/zwaf325', 'Cohorte de la misma clínica. 4.282 adultos de 46 a 75 años, mediana de 12,3 años, 665 muertes. 3,7 % (10 puntos) frente a 42,1 % (0 a 4), sin ajustar. HR ajustada 3,84 para muertes naturales. De aquí salen el protocolo y la tabla de puntos de la página 6.'),
 ('Yates T, Zaccardi F, Dhalwani NN, et al. Association of walking pace and handgrip strength with all-cause, cardiovascular, and cancer mortality: a UK Biobank observational study. Eur Heart J. 2017;38(43):3232-40.', '10.1093/eurheartj/ehx449', 'Cohorte (UK Biobank). 420.727 adultos sin cáncer ni enfermedad cardiovascular, paso declarado por cada persona, 6,3 años. Lento frente a ligero: HR de 1,31 a 2,16 en mujeres y de 1,41 a 2,01 en hombres, según el índice de masa corporal.'),
 ('Leong DP, Teo KK, Rangarajan S, et al. Prognostic value of grip strength: findings from the Prospective Urban Rural Epidemiology (PURE) study. Lancet. 2015;386(9990):266-73.', '10.1016/S0140-6736(14)62000-6', 'Cohorte (PURE). 139.691 adultos de 35 a 70 años, 17 países, mediana de 4 años. Por cada 5 kg menos de agarre: HR 1,16 de muerte por cualquier causa. Predictor más fuerte que la presión sistólica. Piden comprobar si ganar fuerza reduce la mortalidad.'),
 ('Liu CJ, Latham NK. Progressive resistance strength training for improving physical function in older adults. Cochrane Database Syst Rev. 2009;(3):CD002759.', '10.1002/14651858.CD002759.pub2', 'Revisión Cochrane de ensayos. 121 ensayos, 6.700 personas mayores. Levantarse de la silla: diferencia estandarizada de 0,94 a favor del entrenamiento de fuerza.'),
 ('Lesinski M, Hortobágyi T, Muehlbauer T, Gollhofer A, Granacher U. Effects of balance training on balance performance in healthy older adults: a systematic review and meta-analysis. Sports Med. 2015;45(12):1721-38.', '10.1007/s40279-015-0375-y', 'Revisión con metaanálisis. 23 ensayos, 65 años o más. Mejores resultados con 11 o 12 semanas y tres sesiones por semana.'),
 ('Seeley SC, Skelton DA, Tan CW, Stansfield B, Dall PM. Comparing the impact of active floor-rise training with video demonstration on fear of falling and independent floor-rise ability in older adults living in the community: a pilot cluster randomised controlled trial. Age Ageing. 2026;55(3).', '10.1093/ageing/afag064', 'Ensayo piloto. 61 personas de 65 años o más, 49 analizadas. Cinco sesiones semanales de 20 minutos. Levantarse solo desde tumbado, con una silla de apoyo: del 77 % al 100 % en el grupo que practicó. El grupo que vio un vídeo se quedó en el 63 %.'),
 ('Labott BK, Bucht H, Morat M, Morat T, Donath L. Effects of exercise training on handgrip strength in older adults: a meta-analytical review. Gerontology. 2019;65(6):686-98.', '10.1159/000501203', 'Metaanálisis. 24 ensayos, 3.018 personas, media de 73 años. Efecto pequeño del ejercicio sobre el agarre (diferencia estandarizada 0,28).'),
]
refs = ''.join(f'<div class="ref"><span>{k + 1}</span><div><p>{t} {DOI(d)}</p><p class="n">{n}</p></div></div>' for k, (t, d, n) in enumerate(REFS))
P10 = pagina(10, '', 'Referencias', 'Cada cifra, con su población y su fuente', 'Comprobadas en PubMed, diciembre de 2026. Toca el DOI para abrir el artículo. Todo lo que no es un ensayo es una asociación.', f'<div class="refs">{refs}</div>', '', 'Cada cifra, con su fuente')

# ---------------------------------------------------------------- 11 · cierre
c = ilu('cierre')
P11 = f'''<div class="pag cierre">{c or '<div class="hueco-ilu"></div>'}<p class="com">“</p>
<h2>Una pierna, una silla, el suelo, el paso y la mano. Cinco casillas, cuatro en casa y una con aparato.</h2>
<h2>Garantía no hay, y no te la voy a prometer.</h2>
<h2 class="oro">Y si te falta alguna, ya sabes por dónde empezar.</h2>
<p class="ante">Esta semana</p>
<div class="lista"><div><i></i>Haz hoy las cuatro de casa y apunta la fecha en la hoja de la página 3.</div><div><i></i>Puntúa el suelo con la tabla de la página 6.</div><div><i></i>Si te falta alguna, empieza por dos días de fuerza a la semana.</div><div><i></i>Dentro de doce semanas, repite las pruebas.</div></div>
<p class="sig">Si te has quedado con ganas de más pruebas: <a href="{YT_40}">el vídeo de las cuatro pruebas a los cuarenta</a>. Fuerza Basada en Evidencia · guía del vídeo de las cinco casillas a los cincuenta.</p>
<div class="pie"><span class="m">{SVG}Fuerza Basada en Evidencia</span><span></span><b>{TOTAL}/{TOTAL}</b></div></div>'''

import re
def html():
    CUERPO = re.sub(r'(\d) %', r'\1&nbsp;%', P1 + P2 + P3 + P4 + P5 + P6 + P7 + P8 + P9 + P10 + P11)
    f = base64.b64encode(open(RAIZ + 'img/archivo.woff2', 'rb').read()).decode()
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Las cinco casillas a los 50</title><meta name="author" content="Pelayo Fernández Cidón">
<style>@font-face{{font-family:Archivo;src:url(data:font/woff2;base64,{f}) format("woff2");font-weight:100 900}}{open(AQUI + '/guia.css', encoding='utf-8').read()}</style></head><body>
{CUERPO}</body></html>'''

async def pdf(ent, sal):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 794, 'height': 1123})
        await pg.goto('file://' + ent); await pg.evaluate('document.fonts.ready')
        # avisa de lo que se sale de la página o pisa la frase de abajo
        av = await pg.evaluate('''() => [...document.querySelectorAll('.pag')].map((p, i) => { const r = p.getBoundingClientRect(), f = p.querySelector('.frase'), pie = p.querySelector('.pie'); const tope = (f || pie).getBoundingClientRect().top; let fin = 0; for (const x of p.children) { if (x === f || x === pie || getComputedStyle(x).position === 'absolute') continue; fin = Math.max(fin, x.getBoundingClientRect().bottom); } return [i + 1, Math.round(tope - fin)]; })''')
        for n, hueco in av: print(f'  pág. {n}: {"AVISO, se pisa " + str(-hueco) + " px" if hueco < 6 else "libre " + str(hueco) + " px"}')
        await pg.pdf(path=sal, format='A4', print_background=True, margin={'top': '0', 'right': '0', 'bottom': '0', 'left': '0'}, prefer_css_page_size=True)
        await b.close()

if __name__ == '__main__':
    os.makedirs(SAL, exist_ok=True); r = f'{SAL}/{NOMBRE}'
    # capa «futuro» (22/12/2026): 50 mejoras de aspecto por página, sin tocar el texto. futuro.py y futuro.css están junto a guia.css
    sys.path.insert(0, AQUI); import futuro
    open(r + '.html', 'w', encoding='utf-8').write(futuro.aplica(html()))
    asyncio.run(pdf(r + '.html', r + '.pdf')); print(r + '.pdf', os.path.getsize(r + '.pdf') // 1024, 'KB')
