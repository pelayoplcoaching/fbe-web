#!/usr/bin/env python3
"""Guía del vídeo del 24/1/2027, «La última serie y la hoja de doce semanas» (ganar músculo después de los 50).
python3 build.py -> salida/guia-la-ultima-serie-y-la-hoja-de-doce-semanas.html y .pdf
Mismas piezas y estilos que las guías de las cinco casillas y de la cinta (../guia/guia.css). Las imágenes son opcionales:
si existe img/<nombre>.(png|jpg|webp) se coloca; si no, el hueco se cierra solo."""
import asyncio, base64, io, os, re, sys
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.join(os.path.dirname(AQUI), 'guia')
RAIZ = '/home/claude/fbe-web/'
SAL = os.path.join(os.path.dirname(AQUI), 'salida'); NOMBRE = 'guia-la-ultima-serie-y-la-hoja-de-doce-semanas'
LOBO = open(BASE + '/lobo.txt').read()
SVG = f'<svg viewBox="150 82 954 1092" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="{LOBO}"/></svg>'
TOTAL = 11
EXTRA = '''
table.precio td{padding:10px 12px}table.precio td:first-child{width:38mm;font-weight:800}
table.prueba th{text-align:center}table.prueba th:first-child{text-align:left}
table.prueba td{padding:13px 8px;text-align:center;border-left:1px solid var(--linea)}table.prueba td:first-child{border-left:0;text-align:left;width:52mm}
table.prueba td.d{background:#fbf5e3;width:24mm}
table.doce{font-size:8.6pt;table-layout:fixed;width:100%}table.doce th{text-align:center;padding:7px 4px 9px;font-weight:700}table.doce th:first-child{text-align:left;width:19mm}
table.doce th .hueco{width:26mm;margin-top:7px;display:block;margin-left:auto;margin-right:auto}
.pag.densa table.doce td{padding:12px 2px 10px;text-align:center;border-left:1px solid var(--linea);color:var(--gris);font-size:7.6pt;white-space:nowrap}
table.doce td:first-child{border-left:0;text-align:left;font-weight:800;color:var(--tinta);font-size:9pt;padding-left:8px}
table.doce td .hueco{width:8mm;margin:0 1px}table.doce td .hueco.l2{width:13mm}
table.doce tr.c td{background:#faf9ff}
table.prot td,table.prot th{text-align:center}table.prot td:first-child,table.prot th:first-child{text-align:left}
table.prot td{padding:8px 9px;font-weight:700}table.prot td:first-child{font-weight:800}table.prot td.c{background:#faf9ff;border-left:1px solid var(--linea)}
table.prot td.k{background:#fbf5e3;border-left:1px solid var(--linea)}
.pag.refs20 .ref{padding:5.6px 0}.pag.refs20 .ref p{font-size:7.6pt;line-height:1.33}.pag.refs20 .ref p.n{font-size:7.2pt;margin-top:1px}
'''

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

def chips(*c): return '<div class="chips">' + ''.join(f'<span class="chip">{x}</span>' for x in c) + '</div>'
H = '<span class="hueco c"></span>'; HL = '<span class="hueco"></span>'
DOI = lambda d: f'<a href="https://doi.org/{d}">doi: {d}</a>'
YT_2D = 'https://youtu.be/HsOL8cev4d4'
WEB = 'https://fuerzabasadaenevidencia.com/'

# ---------------------------------------------------------------- 1 · portada
FICHAS = [('Paso 1', 'El peso', 'De 6 a 12 repeticiones'), ('Paso 2', 'El esfuerzo', '1 o 2 en la recámara'), ('Paso 3', 'Las series', '2 o 3, y 2 o 3 días'), ('Paso 4', 'Progresar', 'Sube al llegar a 12'), ('La prueba', 'La última serie', 'Cuenta las que salen')]
fichas = ''.join(f'<div class="ficha{" q5" if k == 4 else ""}"><small>{a}</small><span class="cb{"" if k == 4 else " ok"}"></span>{"<em>¿TE SOBRAN?</em>" if k == 4 else ""}<b>{b}</b><span class="q">{c}</span></div>' for k, (a, b, c) in enumerate(FICHAS))
INDICE = [('01', '¿A mi edad todavía se gana músculo?', 2), ('02', '¿Entonces es verdad que no es el peso?', 3), ('03', 'Lo que nadie te explica', 4), ('04', 'La prueba de la última serie', 5), ('05', '¿Y qué peso pongo? Los cuatro pasos', 6), ('06', 'Tu hoja de doce semanas', 7), ('07', 'La proteína, al día y por comida', 8), ('08', 'La parte de médico', 9)]
P1 = f'''<div class="pag portada"><div class="arr"><span class="mar">{SVG}Fuerza Basada en Evidencia</span><span class="gratis">Guía gratuita</span></div>
<div class="fichas">{fichas}</div>
<p class="ante">Guía del vídeo · Ganar músculo después de los 50</p>
<h1>La última serie y la hoja de doce semanas</h1>
<p class="sub">Llevas semanas viendo vídeos que te dicen que, para ganar músculo después de los cincuenta, el secreto no es el peso. Qué hay de cierto, qué es falso y qué peso poner en tus series. Con la prueba de la última serie, la tabla de proteína y tu hoja de doce semanas.</p>
<div class="indice"><p>Dentro de esta guía · {TOTAL} páginas</p><ol>{''.join(f'<li><b>{a}</b>{b}<i>pág. {c}</i></li>' for a, b, c in INDICE)}</ol></div>
<p class="meta">Pelayo Fernández Cidón · médico internista y prescriptor de ejercicio físico · Evidencia comprobada en PubMed, diciembre de 2026</p>
<div class="pie"><span class="m">{SVG}Fuerza Basada en Evidencia</span><span></span><b>1/{TOTAL}</b></div></div>'''

# ---------------------------------------------------------------- 2 · ¿a mi edad?
dato2 = '''<div class="tj noche"><div class="dato"><div><p class="cifra">1.328</p><p class="de">personas de entre 50 y 83 años que no entrenaban fuerza</p></div>
<div><span class="ante">Un metaanálisis, es decir, un estudio que junta los resultados de muchos estudios</span><h3>Después de unas veinte semanas de pesas habían ganado, de media, algo más de un kilo de masa magra</h3><p>Reunió cuarenta y nueve trabajos.</p></div></div></div>'''
P2 = pagina(2, '01', 'La pregunta de fondo', '¿A mi edad todavía se gana músculo?', 'Sí, y está medido.', f'''
{dato2}
<div class="tj borde">{mini('un-kilo', '<span class="ante">Con su letra pequeña</span><h3>Es el cambio de antes a después</h3>')}<p style="margin-top:6px">No la diferencia con un grupo que no entrenaba. Y la masa magra, es decir, todo lo que no es grasa, incluye el músculo pero no es solo músculo.</p></div>
<div class="dos"><div class="tj borde m"><span class="ante">¿Y la fuerza?</span>{chips('Más de 1.000 personas', '50 años o más')}<p>En otro análisis del mismo equipo, subió entre una cuarta parte y un tercio según el ejercicio. Eso sí, con diferencias de un estudio a otro.</p></div>
<div class="tj borde m"><span class="ante">«Ya, Pelayo, pero es que yo paso de los setenta»</span>{chips('22 ensayos', '75 años o más')}<p>Ganaron fuerza de forma clara, también por encima de los ochenta. Masa muscular ganaron menos, y en el agarre no se vio una mejora clara.</p></div></div>
<div class="tj borde v">{con_ilu('<span class="ante">¿Y con qué peso entrenaban en el primer metaanálisis?</span><h3>De media, al 75 % de su máximo</h3><p>Es decir, del peso más alto que cada persona podía levantar una sola vez. Eso no son precisamente mancuernas pequeñas.</p>', 'tres-cuartos')}</div>''', 'A tu edad se gana. La duda es cuánto peso hace falta.', '¿Se gana músculo?')

# ---------------------------------------------------------------- 3 · ¿no es el peso?
meta3 = f'''<span class="ante">Lo dicen dos metaanálisis</span>{chips('El mayor: 28 estudios', 'Más de 700 adultos sanos')}
<h3>Con cada serie hasta el fallo, la masa muscular crece de forma parecida</h3><p>Un grupo entrena con cargas altas y otro con cargas bajas. El fallo muscular es no poder completar una repetición más.</p>'''
P3 = pagina(3, '02', 'La parte cierta', '¿Entonces es verdad que no es el peso?', 'Para la masa muscular, en buena parte sí.', f'''
<div class="tj">{con_ilu(meta3, 'pesado-vs-ligero', True)}</div>
<div class="tj borde m"><span class="ante">«Ya, Pelayo, pero eso será en gente joven.» En mayores también se ha probado</span>{chips('56 personas mayores', '12 semanas', 'Prensa y extensión de pierna')}
<h3>Al 80 % de su máximo o al 20 %: el músculo del muslo creció de forma similar</h3></div>
<div class="tj">{mini('cien-repeticiones', '<span class="ante">¿A qué precio?</span><h3>De ochenta a cien repeticiones seguidas en cada ejercicio</h3>')}
<table class="precio" style="margin-top:8px"><tbody><tr><td>El grupo del 80 %</td><td>Dos series de diez a quince repeticiones.</td></tr>
<tr><td>El grupo del 20 %</td><td>Una sola serie de ochenta a cien, hasta el fallo.</td></tr></tbody></table></div>
<div class="dos"><div class="tj borde">{mini('sarten', '<span class="ante">La comparación</span><h3>Es como fregar una sartén quemada</h3>')}<p style="margin-top:6px">Puedes apretar fuerte diez veces o pasar el estropajo suave cien veces, y la sartén acaba limpia igual. Lo que no funciona es pasarlo suave diez veces.</p></div>
<div class="tj borde v"><span class="ante">¿Hay que llegar al fallo en todas las series?</span><h3>No hace falta</h3><p>Los estudios que lo han comparado no encuentran una ventaja clara entre llegar y quedarse cerca, aunque el músculo parece crecer más cuanto más cerca del fallo termina la serie.</p><p class="n">Casi todo esto se ha medido en jóvenes.</p></div></div>''', 'El esfuerzo decide cuánto músculo ganas. Esa es la parte cierta de lo que has oído.', '¿No es el peso?')

# ---------------------------------------------------------------- 4 · lo que nadie te explica
una = '''<span class="ante">La primera</span><h3>La fuerza sí depende de la carga</h3><p>En esos mismos estudios, quien entrenaba con cargas altas ganaba más fuerza máxima. También en el ensayo de las personas mayores.</p>
<p class="n">Mi criterio: pasados los cincuenta, la fuerza es la que te levanta de la silla y te sube las escaleras con la compra.</p>'''
dato4 = '''<div class="tj noche"><div class="dato"><div><p class="cifra">451</p><p class="de">personas de 66 años de media, en Dinamarca</p></div>
<div><span class="ante">La segunda: ¿qué queda con los años?</span><h3>Cuatro años después de empezar, el grupo de cargas altas conservaba la fuerza de piernas del primer día</h3><p>Tres grupos: un año de máquinas con cargas altas, un año de gomas y peso corporal a intensidad moderada, o seguir con su vida. El grupo que no entrenó la había perdido, y el de intensidad moderada se quedó a medio camino.</p></div></div></div>'''
tres = f'''<span class="ante">La tercera</span><h3>Cuando el peso lo eliges tú, eliges poco</h3>{chips('18 estudios', '368 personas sanas')}
<p>De media, la gente escoge más o menos la mitad de su máximo, y da casi igual la edad o la experiencia. A quien empieza le puede bastar, según los propios autores.</p>
<p class="n">El problema, y esto ya es criterio mío, es quedarse ahí durante meses.</p>'''
P4 = pagina(4, '03', 'La parte que falta', 'Lo que nadie te explica', '«Pues entonces entreno siempre con poco peso, que es más cómodo.» Son tres cosas.', f'''
<div class="tj borde m">{con_ilu(una, 'silla-escaleras')}</div>
{dato4}
<div class="tj borde">{mini('cuatro-anos', '<span class="ante">Con su letra pequeña</span><h3>Los grupos se diferenciaban en más cosas que el peso</h3>')}<p style="margin-top:6px">Solo el de cargas altas entrenaba en un gimnasio con supervisión. Y no todo se conservó: la potencia, es decir, la fuerza hecha con rapidez, y la masa magra de las piernas bajaron en los tres grupos.</p></div>
<div class="tj borde v">{con_ilu(tres, 'la-mitad')}</div>''', 'El peso ligero es una opción con su precio, no un secreto.', 'Lo que nadie te explica')

# ---------------------------------------------------------------- 5 · la prueba de la última serie
caso = f'''<span class="ante">Lo veo con mis atletas de más de cincuenta</span><h3>Las mismas tres series de quince y el mismo peso desde hace meses</h3>
<p>Y cuando grabamos la última serie les sobran muchas repeticiones.</p><p class="n">Es lo primero que reviso en <a href="{WEB}esencial.html">FBE Esencial</a>, mi aplicación de entrenamiento.</p>'''
def fila_p(): return f'<tr><td>{HL}</td><td>{H} kg</td><td>{H}</td><td>{H}</td><td class="d">{H}</td></tr>'
prueba = f'''<div class="tj"><span class="ante">Tu prueba</span>
<table class="prueba"><thead><tr><th>Ejercicio de máquina</th><th>Mi peso habitual</th><th>Mi número habitual</th><th>Las que han salido</th><th>De más</th></tr></thead><tbody>{fila_p()}{fila_p()}{fila_p()}</tbody></table>
<p class="n" style="margin-top:7px">«Mi número habitual» son las repeticiones que sueles hacer en esa serie. «De más», las que han salido menos tu número habitual.</p></div>'''
P5 = pagina(5, '04', 'Para apuntar', 'La prueba de la última serie', '¿Te pasa a ti? Para comprobarlo, la prueba explicada paso a paso.', f'''
<div class="tj">{con_ilu(caso, 'ultima-serie')}</div>
<div class="tj"><span class="ante">Cómo se hace · Mi criterio</span><ol class="pasos">
<li>Elige un ejercicio de máquina y pon tu peso habitual.</li>
<li>Haz tus series como siempre.</li>
<li>En la última serie, sigue hasta que no salga otra repetición con buena técnica.</li>
<li>Cuenta las que han salido y compáralas con tu número habitual.</li></ol></div>
{prueba}
<div class="dos"><div class="tj borde m"><span class="ante">Cómo se lee</span><h3>Cuatro o más por encima de tu número habitual: ese peso se queda corto</h3></div>
<div class="tj borde"><span class="ante">Por qué hace falta contarlas</span>{chips('414 personas')}<p>En una revisión, la gente se quedaba corta al calcular cuántas repeticiones le faltaban para el fallo: casi una, de media. El error crece en las series de más de doce.</p></div></div>''', 'Si al acabar podrías hacer otras seis mientras comentas el partido, ese peso se te queda corto.', 'La última serie', 'densa')

# ---------------------------------------------------------------- 6 · los cuatro pasos
P6 = pagina(6, '05', 'El plan', '¿Y qué peso pongo?', '«Vale, Pelayo. ¿Y qué peso pongo?» Te lo doy en cuatro pasos.', f'''
<div class="dos"><div class="tj borde m">{mini('ico-peso', '<span class="ante">Uno · El peso</span><h3>Entre seis y doce repeticiones</h3>')}<p style="margin-top:6px">Elige un peso con el que te salgan entre seis y doce. Es el rango que usaba el grupo de cargas altas del estudio danés.</p><p class="n">Si una articulación no te deja, o entrenas en casa, vale un peso más ligero con series largas hasta casi no poder más.</p></div>
<div class="tj borde m">{mini('ico-esfuerzo', '<span class="ante">Dos · El esfuerzo</span><h3>Una o dos repeticiones en la recámara</h3>')}<p style="margin-top:6px">Mi criterio: la serie termina cuando te quedan una o dos repeticiones en la recámara, es decir, cuando podrías hacer como mucho una o dos más.</p></div></div>
<div class="dos"><div class="tj borde m">{mini('ico-series', '<span class="ante">Tres · Las series</span><h3>Dos o tres por ejercicio, dos o tres días por semana</h3>')}<p style="margin-top:6px">Es lo que hacían de media esos programas. En el metaanálisis del principio, hacer más series se asociaba con ganar más masa magra.</p></div>
<div class="tj borde m">{mini('ico-progresar', '<span class="ante">Cuatro · Progresar</span><h3>Sube el peso cuando te salgan doce repeticiones en todas las series</h3>')}<p style="margin-top:6px">Entonces vuelve a empezar desde seis u ocho.</p><p class="n">En un ensayo de ocho semanas con jóvenes que ya entrenaban, subir repeticiones y subir kilos funcionó parecido. En mayores de cincuenta, aquí aplico mi criterio.</p></div></div>
<div class="tj noche"><span class="ante">Los cuatro, de un vistazo</span><h3>De 6 a 12 repeticiones · 1 o 2 en la recámara · 2 o 3 series · sube al llegar a 12</h3></div>
<div class="tj borde v">{con_ilu('<span class="ante">Para aplicarlo</span><h3>La rutina del vídeo de los dos días</h3><p>La tienes en <a href="' + YT_2D + '">el vídeo de la rutina de dos días</a> y en su guía, en <a href="' + WEB + 'dosdias">fuerzabasadaenevidencia.com/dosdias</a>.</p>', 'dos-dias')}</div>''', 'Con esto ya sabes qué poner en la barra el lunes.', 'Los cuatro pasos')

# ---------------------------------------------------------------- 7 · la hoja de doce semanas
celda = f'{H} kg · {H.replace("hueco c", "hueco c l2")} rep.'
filas7 = ''.join(f'<tr{" class=\'c\'" if k % 2 == 0 else ""}><td>Semana {k}</td>' + f'<td>{celda}</td>' * 4 + '</tr>' for k in range(1, 13))
hoja7 = f'''<div class="tj"><table class="doce"><thead><tr><th></th>{''.join(f"<th>Ejercicio {k}{HL}</th>" for k in (1, 2, 3, 4))}</tr></thead><tbody>{filas7}</tbody></table>
<p class="n" style="margin-top:7px">Arriba, el nombre de cada ejercicio. En cada casilla, el peso y las repeticiones de cada serie.</p></div>'''
P7 = pagina(7, '06', 'Para apuntar', 'Tu hoja de doce semanas', 'Para apuntar pesos y repeticiones de cada ejercicio, con la regla de subir al llegar a doce.', f'''
{hoja7}
<div class="dos"><div class="tj borde m">{mini('subir-peso', '<span class="ante">La regla · Mi criterio</span><h3>Doce repeticiones en todas las series: sube el peso</h3>')}<p style="margin-top:6px">Entonces vuelve a empezar desde seis u ocho.</p></div>
<div class="tj borde"><span class="ante">Cada semana</span><h3>Dos o tres series por ejercicio, dos o tres días</h3><p class="n">Y cada serie termina con una o dos repeticiones en la recámara.</p></div></div>''', '¿Cuándo subes el peso? Cuando te salgan doce repeticiones en todas las series.', 'La hoja de doce semanas', 'densa')

# ---------------------------------------------------------------- 8 · la proteína
def gr(x): return f'{x:.0f} g'
PESOS = (50, 60, 70, 80, 90, 100)
filas8 = ''.join(f'<tr><td>{p} kg</td><td class="c">{gr(p * 1.2)}</td><td class="c">{gr(p * 1.6)}</td><td class="k">{gr(p * 0.4)}</td></tr>' for p in PESOS)
tabla8 = f'''<div class="tj"><span class="ante">¿Cuánta te corresponde? Según lo que peses</span>
<table class="prot"><thead><tr><th>Tu peso</th><th>Al día, con 1,2 g por kilo</th><th>Al día, con 1,6 g por kilo</th><th>Por comida, con 0,40 g por kilo</th></tr></thead><tbody>{filas8}</tbody></table>
<p class="n" style="margin-top:7px">Las cifras de la tabla son la cuenta de esos gramos por cada kilo de tu peso. Entre un peso y otro, la cifra intermedia.</p></div>'''
dato8 = '''<div class="tj noche"><div class="dato"><div><p class="cifra">⅓ kg</p><p class="de">más de masa magra, de media, al añadir proteína</p></div>
<div><span class="ante">49 ensayos con más de 1.800 personas</span><h3>Añadir proteína dio de media un tercio de kilo más de masa magra sobre lo que ya daba el entrenamiento</h3><p>Y el efecto bajaba con la edad.</p></div></div></div>'''
P8 = pagina(8, '07', 'La tabla', 'La proteína, al día y por comida', '«Pelayo, ¿y la proteína?» Suma, pero poco.', f'''
{dato8}
{tabla8}
<div class="dos">
<div class="tj borde m"><span class="ante">Al día · 1,6 g por kilo</span><p class="n">En ese mismo análisis, por encima de unos 1,6 g por kilo y día no se vio ganancia extra. Esa cifra lleva un margen amplio: de 1,03 a 2,20.</p></div>
<div class="tj borde m"><span class="ante">Al día · 1,2 g por kilo</span><p class="n">En otro análisis de 74 ensayos, en mayores de 65 años el efecto se vio con 1,2 a 1,59 g por kilo y día. Lo firman autores de Abbott, Givaudan e IFF.</p></div>
</div>
<div class="tj borde">{con_ilu('<span class="ante">Por comida · 0,40 g por kilo</span><p class="n">Sale de un estudio de mecanismo en hombres sanos de unos 71 años: mide la síntesis de proteína del músculo, no la masa muscular.</p>', 'proteina-comidas')}</div>
<p class="n" style="font-size:7.8pt;color:var(--gris)">Información general, no una pauta individual. Si tienes una enfermedad del riñón, cuánta proteína tomar lo decide tu médico.</p>''', 'La proteína suma, pero poco.', 'La proteína', 'densa')

# ---------------------------------------------------------------- 9 · la parte de médico
seguro = '''<span class="ante">Ahora, la parte de médico</span><h3>Entrenar fuerza es seguro para la mayoría</h3><p>En los ensayos con mayores de setenta y cinco años apenas se comunicaron efectos adversos.</p>'''
P9 = pagina(9, '08', 'La parte de médico', 'Cuándo consultar, y molestia frente a dolor', 'Entrenar fuerza es seguro para la mayoría. Pero hay casos en los que se consulta antes de empezar.', f'''
<div class="tj">{con_ilu(seguro, 'medico', ancho='36mm')}</div>
<div class="tj borde r"><span class="ante" style="color:var(--rojo)">Consulta antes de empezar si tienes…</span><div class="rojo-l"><div>Una enfermedad del corazón</div><div>Una enfermedad del riñón</div><div>Diabetes</div></div>
<p class="n" style="margin-top:8px">Y mi criterio de médico: también si notas dolor en el pecho, mareo o falta de aire con esfuerzos pequeños.</p></div>
<p style="font-size:11.4pt;font-weight:700;margin:0 2px 3.5mm">El mismo criterio para distinguir la molestia del dolor.</p>
<div class="dos"><div class="tj borde v"><span class="ante">Molestia</span><h3>Las agujetas son esperables</h3></div>
<div class="tj borde r"><span class="ante" style="color:var(--rojo)">Dolor</span><h3>Un dolor agudo en una articulación, o uno que sigue al día siguiente en reposo</h3><p>Es motivo para parar y que te lo miren.</p></div></div>
<p class="n" style="font-size:7.8pt;color:var(--gris)">Información general, no una valoración individual. Si tienes una enfermedad o tomas medicación, coméntalo con tu médico.</p>''', 'Un dolor agudo en una articulación es motivo para parar y que te lo miren.', 'La parte de médico')

# ---------------------------------------------------------------- 10 · referencias
REFS = [
 ('Peterson MD, Sen A, Gordon PM. Med Sci Sports Exerc. 2011;43(2):249-58.', '10.1249/MSS.0b013e3181eb6265', 'Metaanálisis. 49 estudios, 1.328 personas de 50 a 83 años, sin entrenar. +1,1 kg de masa magra (IC 95 %: 0,9 a 1,2) en unas 20 semanas. Cambio de antes a después. Más series, más ganancia; más edad, menos.'),
 ('Peterson MD, Rhea MR, Sen A, Gordon PM. Ageing Res Rev. 2010;9(3):226-37.', '10.1016/j.arr.2010.03.004', 'Metaanálisis. 47 estudios, 1.079 personas de 50 años o más. La fuerza sube del 24 % al 33 % según el ejercicio, con heterogeneidad entre estudios.'),
 ('Grgic J, et al. Sports Med. 2020;50(11):1983-99.', '10.1007/s40279-020-01331-7', 'Metaanálisis de 22 ensayos en personas de 75 años o más. Fuerza: efecto claro, también en mayores de 80. Tamaño muscular: efecto menor. El agarre no cambió. Pocos efectos adversos comunicados.'),
 ('Lopez P, et al. Med Sci Sports Exerc. 2021;53(6):1206-16.', '10.1249/MSS.0000000000002585', 'Metaanálisis en red. 28 estudios, 747 adultos sanos, series al fallo. Sin diferencias de hipertrofia entre cargas; más fuerza con cargas altas y moderadas.'),
 ('Schoenfeld BJ, Grgic J, Ogborn D, Krieger JW. J Strength Cond Res. 2017;31(12):3508-23.', '10.1519/JSC.0000000000002200', 'Metaanálisis. 21 estudios, series al fallo. Hipertrofia similar con cargas bajas y altas; más fuerza máxima con carga alta.'),
 ('Van Roie E, et al. Exp Gerontol. 2013;48(11):1351-61.', '10.1016/j.exger.2013.08.010', 'Ensayo aleatorizado. 56 personas mayores, 12 semanas, prensa y extensión de pierna hasta el fallo: 80 % (2 series de 10 a 15), 20 % (1 serie de 80 a 100) y mixto. Volumen muscular similar; más fuerza máxima con carga alta y con el mixto.'),
 ('Csapo R, Alegre LM. Scand J Med Sci Sports. 2016;26(9):995-1006.', '10.1111/sms.12536', 'Metaanálisis. 15 estudios, 448 personas, 67,8 años de media. Con carga alta frente a moderada, la fuerza tiende a mejorar más (p = 0,06).'),
 ('Refalo MC, et al. Sports Med. 2023;53(3):649-65.', '10.1007/s40279-022-01784-y', 'Metaanálisis. 15 estudios. Llegar al fallo no supera a quedarse cerca para ganar músculo.'),
 ('Grgic J, Schoenfeld BJ, Orazem J, Sabol F. J Sport Health Sci. 2022;11(2):202-11.', '10.1016/j.jshs.2021.01.007', 'Metaanálisis. 15 estudios, todos en adultos jóvenes. Sin diferencia entre llegar al fallo y no llegar.'),
 ('Robinson ZP, et al. Sports Med. 2024;54(9):2209-31.', '10.1007/s40279-024-02069-2', 'Metarregresiones exploratorias. Más hipertrofia cuanto más cerca del fallo termina la serie.'),
 ('Bloch-Ibenfeldt M, et al. BMJ Open Sport Exerc Med. 2024;10(2):e001899.', '10.1136/bmjsem-2024-001899', 'Ensayo aleatorizado con seguimiento. 451 personas, tres grupos, un año. A los 4 años (369 personas), la fuerza de piernas se mantuvo con cargas altas (149,7 a 151,5 Nm) y bajó en los otros dos. Potencia y masa magra de piernas bajaron en los tres.'),
 ('Steele J, et al. Sports Med. 2022;52(12):2909-23.', '10.1007/s40279-022-01717-9', 'Revisión con metaanálisis exploratorio. 18 estudios, 368 personas sanas. Carga elegida: 53 % del máximo de media (49 a 58). Una sola sesión.'),
 ('Halperin I, et al. Sports Med. 2022;52(2):377-90.', '10.1007/s40279-021-01559-x', 'Revisión con metaanálisis exploratorio. 414 personas. Al predecir las repeticiones que faltan para el fallo se quedan cortas en 0,95. El error crece en series de más de 12.'),
 ('Plotkin D, et al. PeerJ. 2022;10:e14142.', '10.7717/peerj.14142', 'Ensayo aleatorizado. 43 personas con al menos un año de entrenamiento, 8 semanas. Subir repeticiones o subir carga: resultados parecidos.'),
 ('Morton RW, et al. Br J Sports Med. 2018;52(6):376-84.', '10.1136/bjsports-2017-097608', 'Metaanálisis de 49 ensayos, 1.863 personas. Añadir proteína: +0,30 kg de masa libre de grasa sobre el entrenamiento. Sin ganancia extra por encima de unos 1,6 g por kilo y día. El efecto baja con la edad.'),
 ('Nunes EA, et al. J Cachexia Sarcopenia Muscle. 2022;13(2):795-810.', '10.1002/jcsm.12922', 'Metaanálisis de 74 ensayos. En mayores de 65 años, efecto sobre la masa magra con 1,2 a 1,59 g por kilo y día. Conflicto de interés: firman autores de Abbott, Givaudan e IFF.'),
 ('Moore DR, et al. J Gerontol A Biol Sci Med Sci. 2015;70(1):57-62.', '10.1093/gerona/glu103', 'Estudio de mecanismo, análisis retrospectivo. Hombres sanos de unos 71 años frente a unos 22: la síntesis de proteína del músculo toca techo con 0,40 g por kilo en una comida en los mayores y 0,24 en los jóvenes.'),
 ('Riebe D, et al. Med Sci Sports Exerc. 2015;47(11):2473-9.', '10.1249/MSS.0000000000000664', 'Consenso del ACSM. El cribado antes de empezar se decide por la actividad actual, los síntomas o la enfermedad cardiovascular, metabólica o renal conocida, y la intensidad buscada.'),
]
refs = ''.join(f'<div class="ref"><span>{k + 1}</span><div><p>{t} {DOI(d)}</p><p class="n">{n}</p></div></div>' for k, (t, d, n) in enumerate(REFS))
P10 = pagina(10, '', 'Referencias', 'Cada cifra, con su población y su fuente', 'Comprobadas en PubMed, diciembre de 2026. Toca el DOI para abrir el artículo. Leídos enteros, los números 1, 11 y 15; del resto, el resumen.', f'<div class="refs">{refs}</div>', '', 'Cada cifra, con su fuente', 'refs20')

# ---------------------------------------------------------------- 11 · cierre
c = ilu('cierre-musculo')
P11 = f'''<div class="pag cierre">{c or '<div class="hueco-ilu"></div>'}<p class="com">“</p>
<h2>Un kilo de masa magra en veinte semanas. Series de seis a doce repeticiones. Y una o dos en la recámara.</h2>
<h2>Ese kilo es la media de más de mil trescientas personas, no una promesa para ti.</h2>
<h2 class="oro">El esfuerzo decide cuánto músculo ganas. La carga decide cuánta fuerza.</h2>
<p class="ante">Esta semana</p>
<div class="lista"><div><i></i>Haz la prueba de la última serie en un ejercicio de máquina (página 5).</div><div><i></i>Elige un peso con el que te salgan entre seis y doce repeticiones.</div><div><i></i>Apunta pesos y repeticiones en la hoja de doce semanas (página 7).</div><div><i></i>Cuando te salgan doce en todas las series, sube el peso.</div></div>
<p class="sig">Para aplicarlo tienes la rutina del vídeo de los dos días: <a href="{YT_2D}">el vídeo</a>. Fuerza Basada en Evidencia · guía del vídeo de ganar músculo después de los cincuenta.</p>
<div class="pie"><span class="m">{SVG}Fuerza Basada en Evidencia</span><span></span><b>{TOTAL}/{TOTAL}</b></div></div>'''

def html():
    CUERPO = re.sub(r'(\d) %', r'\1&nbsp;%', P1 + P2 + P3 + P4 + P5 + P6 + P7 + P8 + P9 + P10 + P11)
    f = base64.b64encode(open(RAIZ + 'img/archivo.woff2', 'rb').read()).decode()
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>La última serie y la hoja de doce semanas</title><meta name="author" content="Pelayo Fernández Cidón">
<style>@font-face{{font-family:Archivo;src:url(data:font/woff2;base64,{f}) format("woff2");font-weight:100 900}}{open(BASE + '/guia.css', encoding='utf-8').read()}{EXTRA}</style></head><body>
{CUERPO}</body></html>'''

async def pdf(ent, sal):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 794, 'height': 1123})
        await pg.goto('file://' + ent); await pg.evaluate('document.fonts.ready')
        av = await pg.evaluate('''() => [...document.querySelectorAll('.pag')].map((p, i) => { const f = p.querySelector('.frase'), pie = p.querySelector('.pie'); const tope = (f || pie).getBoundingClientRect().top; let fin = 0; for (const x of p.children) { if (x === f || x === pie || getComputedStyle(x).position === 'absolute') continue; fin = Math.max(fin, x.getBoundingClientRect().bottom); } return [i + 1, Math.round(tope - fin)]; })''')
        for n, hueco in av: print(f'  pág. {n}: {"AVISO, se pisa " + str(-hueco) + " px" if hueco < 6 else "libre " + str(hueco) + " px"}')
        await pg.pdf(path=sal, format='A4', print_background=True, margin={'top': '0', 'right': '0', 'bottom': '0', 'left': '0'}, prefer_css_page_size=True)
        await b.close()

if __name__ == '__main__':
    os.makedirs(SAL, exist_ok=True); os.makedirs(AQUI + '/img', exist_ok=True); r = f'{SAL}/{NOMBRE}'
    # capa «futuro» (22/12/2026): 50 mejoras de aspecto por página, sin tocar el texto. futuro.py y futuro.css están junto a guia.css
    sys.path.insert(0, BASE); import futuro
    open(r + '.html', 'w', encoding='utf-8').write(futuro.aplica(html()))
    asyncio.run(pdf(r + '.html', r + '.pdf')); print(r + '.pdf', os.path.getsize(r + '.pdf') // 1024, 'KB')
