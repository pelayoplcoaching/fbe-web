#!/usr/bin/env python3
"""Guía del vídeo del 17/1/2027, «La cinta y el plan de la semana» (por qué te sale barriga a partir de los 40 y cómo bajarla).
python3 build.py -> salida/guia-la-cinta-y-el-plan-de-la-semana.html y .pdf
Mismas piezas y estilos que la guía de las cinco casillas (../guia/guia.css). Las imágenes son opcionales:
si existe img/<nombre>.(png|jpg|webp) se coloca; si no, el hueco se cierra solo."""
import asyncio, base64, io, os, re, sys
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.join(os.path.dirname(AQUI), 'guia')
RAIZ = '/home/claude/fbe-web/'
SAL = os.path.join(os.path.dirname(AQUI), 'salida'); NOMBRE = 'guia-la-cinta-y-el-plan-de-la-semana'
LOBO = open(BASE + '/lobo.txt').read()
SVG = f'<svg viewBox="150 82 954 1092" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="{LOBO}"/></svg>'
TOTAL = 11
EXTRA = '''
.dib{display:block;width:100%;height:auto}
.dib text{font-family:Archivo,Arial,sans-serif;font-size:10px;font-weight:600;fill:#4b4670;text-anchor:middle}
.dib text.f{font-weight:800;fill:#593ede;font-size:10.5px}
table.cifra td{padding:11px 10px}table.cifra td.c{background:#faf9ff;border-left:1px solid var(--linea);text-align:center;width:44mm;font-weight:700}
table.cifra .sn{display:inline-flex;gap:12px;font-size:9pt;font-weight:600}
table.cinco td{padding:10px 9px}table.cinco td.c{background:#faf9ff;border-left:1px solid var(--linea);text-align:center;width:27mm}
table.cinco td.k{background:#fbf5e3;border-left:1px solid var(--linea);text-align:center;width:20mm}
table.cinco tr.tot td{font-weight:800;background:var(--suave);border-bottom:0}
table.plan{font-size:9pt}table.plan th{text-align:center;padding:6px 2px}table.plan th:first-child{text-align:left}
table.plan td{padding:8px 3px;text-align:center}table.plan td:first-child{text-align:left;font-weight:800;padding-left:8px;width:25mm}
table.plan td.d{border-left:1px solid var(--linea);width:16.5mm}
table.plan td.t{border-left:1px solid var(--linea);background:#faf9ff;width:22mm;font-size:8pt;color:var(--gris)}
table.plan .mn{display:block;border-bottom:1.2px solid #9a98ad;height:13px;margin:0 4px 6px}
table.plan .cb{width:12px;height:12px;border-width:1.6px;border-radius:3px;vertical-align:-2px}
.cuatro{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;margin-top:8px}
.cuatro div{background:var(--suave);border-radius:10px;padding:10px 12px;font-size:8.4pt;color:var(--gris)}
.cuatro b{display:block;font-size:10.4pt;color:var(--tinta);margin-bottom:8px}
.pag.refs20 .ref{padding:4.6px 0}.pag.refs20 .ref p{font-size:7.5pt;line-height:1.32}.pag.refs20 .ref p.n{font-size:7.1pt;margin-top:1px}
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
YT_VISCERAL = 'https://youtu.be/lupvpmTEgWE'
YT_2D = 'https://youtu.be/HsOL8cev4d4'
WEB = 'https://fuerzabasadaenevidencia.com/'

# ---------------------------------------------------------------- 1 · portada
FICHAS = [('Paso 1', 'La cinta', 'Entre la última costilla y la cadera'), ('Paso 2', 'Los cortes', '102 cm en hombres, 88 en mujeres'), ('Paso 3', 'La mitad', 'Cintura menor que media altura'), ('Paso 4', 'El plan', '150 minutos y fuerza'), ('Paso 5', 'Cada 4 semanas', 'Vuelve a medirte')]
fichas = ''.join(f'<div class="ficha{" q5" if k == 4 else ""}"><small>{a}</small><span class="cb{"" if k == 4 else " ok"}"></span>{"<em>¿TU CIFRA?</em>" if k == 4 else ""}<b>{b}</b><span class="q">{c}</span></div>' for k, (a, b, c) in enumerate(FICHAS))
INDICE = [('01', 'Por qué sale: el metabolismo no se te ha parado', 2), ('02', 'Las dos grasas, y por qué importa la cintura', 3), ('03', 'Tu hoja de la cinta', 4), ('04', 'La parte de médico: cinco casillas', 5), ('05', '¿Y si hago abdominales todos los días?', 6), ('06', 'Qué la baja: aeróbico y fuerza', 7), ('07', 'La comida, y el dato que engaña', 8), ('08', 'El plan de la semana', 9)]
P1 = f'''<div class="pag portada"><div class="arr"><span class="mar">{SVG}Fuerza Basada en Evidencia</span><span class="gratis">Guía gratuita</span></div>
<div class="fichas">{fichas}</div>
<p class="ante">Guía del vídeo · La hoja de la cinta y el plan de la semana</p>
<h1>La cinta y el plan de la semana</h1>
<p class="sub">Pasas de los cuarenta y un día el pantalón de siempre no abrocha. Por qué te sale barriga, cómo saber en casa si la tuya preocupa a un médico y qué la baja de verdad. Con tu hoja para medirte y tu plan de la semana.</p>
<div class="indice"><p>Dentro de esta guía · {TOTAL} páginas</p><ol>{''.join(f'<li><b>{a}</b>{b}<i>pág. {c}</i></li>' for a, b, c in INDICE)}</ol></div>
<p class="meta">Pelayo Fernández Cidón · médico internista y prescriptor de ejercicio físico · Evidencia comprobada en PubMed, diciembre de 2026</p>
<div class="pie"><span class="m">{SVG}Fuerza Basada en Evidencia</span><span></span><b>1/{TOTAL}</b></div></div>'''

# ---------------------------------------------------------------- 2 · por qué sale
dato2 = f'''<div class="tj noche"><div class="dato"><div><p class="cifra">6.421</p><p class="de">personas de 29 países, de 8 días a 95 años</p></div>
<div><span class="ante">El estudio</span><h3>Entre los veinte y los sesenta años, el gasto se mantiene estable</h3><p>Midieron cuánta energía gastaban en su vida normal. A igualdad de peso y de masa magra, que es sobre todo músculo, el gasto se mantiene estable entre los veinte y los sesenta años. Empieza a bajar pasados los sesenta.</p></div></div></div>'''
P2 = pagina(2, '01', 'Por qué sale', 'El metabolismo no se te ha parado', '«Es la edad, el metabolismo se me ha parado.» Es la frase que más me repiten. Y es justo lo que se midió.', f'''
{dato2}
<p style="font-size:11.4pt;font-weight:700;margin:0 2px 3.5mm">Entonces, ¿de dónde sale la barriga? De dos sitios.</p>
<div class="dos"><div class="tj borde">{mini('cajon', '<span class="ante">El primero</span><h3>Los kilos llegan despacio</h3>')}<p style="margin-top:6px">En un seguimiento de más de 120.000 adultos estadounidenses sin obesidad, la media ganaba kilo y medio cada cuatro años. Esa ganancia se asociaba con cambios pequeños en la comida, el movimiento, el sueño y las horas de tele.</p><p class="n">Es como el cajón de los trastos de la cocina. Nadie lo llena en un día, y un día deja de cerrar.</p></div>
<div class="tj borde m"><span class="ante">El segundo</span><h3>Con la edad, la grasa se reparte de otra manera</h3><p>Va más al abdomen, y sobre todo a la grasa visceral, es decir, la que rodea los órganos por dentro. Y eso puede pasar aunque tu peso siga igual.</p><p class="n">Sale de una revisión de estudios.</p></div></div>
<div class="dos"><div class="tj borde v">{mini('futbol', '<span class="ante">Mi caso</span><h3>Yo no tuve que esperar a los cuarenta</h3>')}<p style="margin-top:6px">Al empezar la universidad dejé el fútbol y cogí seis kilos. Mi edad era la misma. Lo que había cambiado era mi semana.</p></div>
<div class="tj borde"><span class="ante">En las mujeres hay un momento concreto</span>{chips('156 mujeres sanas', '4 años')}<p>En ese seguimiento, la grasa visceral solo aumentó en las que pasaron la menopausia.</p></div></div>''', 'Los kilos llegan despacio, y con los años la grasa se va más hacia dentro.', 'Por qué sale')

# ---------------------------------------------------------------- 3 · las dos grasas
grasas = '''<span class="ante">¿Toda la barriga es igual? No</span><h3>Hay dos grasas distintas</h3>
<table><tbody><tr><td style="width:30mm"><b>La subcutánea</b></td><td>La que está debajo de la piel y puedes pellizcar.</td></tr>
<tr><td><b>La visceral</b></td><td>La de dentro, la que rodea los órganos. Esa no se pellizca.</td></tr></tbody></table>'''
dato3 = '''<div class="tj noche"><div class="dato"><div><p class="cifra">11 %</p><p class="de">más de riesgo de muerte por cada diez centímetros más de cintura</p></div>
<div><span class="ante">¿Y por qué tanta importancia a un número?</span><h3>Y eso pesaras lo que pesaras</h3><p>En 72 estudios, con dos millones y medio de personas, cada diez centímetros más de cintura se asociaban con un 11 % más de riesgo de muerte.</p><p class="n">Ojo al verbo: se asociaban.</p></div></div></div>'''
P3 = pagina(3, '02', 'Cuál preocupa', 'Las dos grasas, y por qué importa la cintura', 'La grasa de dentro es la que me importa como médico.', f'''
<div class="tj">{con_ilu(grasas, 'dos-grasas', True)}</div>
<div class="tj borde m"><span class="ante">El estudio</span>{chips('3.001 personas', 'Unos 50 años', 'Medidas con escáner')}
<h3>Las dos se asociaban con peor tensión, peor azúcar y peores triglicéridos</h3><p>Los triglicéridos son grasas de la sangre. Pero la visceral se asociaba con más fuerza.</p></div>
{dato3}
<div class="tj borde">{con_ilu('<span class="ante">En casa no tienes escáner</span><h3>Pero tienes una cinta métrica</h3><p>Dónde se pone y qué cifra mirar, en la página siguiente.</p>', 'cinta-vs-bascula')}</div>''', 'Para la barriga, la cinta métrica te dice más que la báscula.', 'Las dos grasas')

# ---------------------------------------------------------------- 4 · la hoja de la cinta
DIBUJO = '''<svg class="dib" viewBox="0 0 240 300" role="img" aria-label="Dónde va la cinta: a media altura entre la última costilla y el hueso de la cadera">
<path d="M62 14C62 14 84 26 120 26C156 26 178 14 178 14C196 22 204 44 200 76C196 108 182 132 178 160C176 176 184 204 192 232C198 254 198 276 196 292L44 292C42 276 42 254 48 232C56 204 64 176 62 160C58 132 44 108 40 76C36 44 44 22 62 14Z" fill="#ECE9FF" stroke="#C4BFFF" stroke-width="2"/>
<path d="M66 92C88 120 152 120 174 92" fill="none" stroke="#B4ACF0" stroke-width="2" stroke-dasharray="4 4"/>
<line x1="26" y1="124" x2="214" y2="124" stroke="#8E84D8" stroke-width="1.4" stroke-dasharray="5 4"/>
<text x="120" y="141">última costilla</text>
<line x1="26" y1="216" x2="214" y2="216" stroke="#8E84D8" stroke-width="1.4" stroke-dasharray="5 4"/>
<text x="120" y="232">hueso de la cadera</text>
<rect x="54" y="162" width="132" height="16" rx="4" fill="#593EDE"/>
<g stroke="#fff" stroke-width="1.4" opacity=".75"><line x1="66" y1="166" x2="66" y2="174"/><line x1="78" y1="166" x2="78" y2="171"/><line x1="90" y1="166" x2="90" y2="174"/><line x1="102" y1="166" x2="102" y2="171"/><line x1="114" y1="166" x2="114" y2="174"/><line x1="126" y1="166" x2="126" y2="171"/><line x1="138" y1="166" x2="138" y2="174"/><line x1="150" y1="166" x2="150" y2="171"/><line x1="162" y1="166" x2="162" y2="174"/><line x1="174" y1="166" x2="174" y2="171"/></g>
<text class="f" x="120" y="197">la cinta, a media altura</text>
<g stroke="#593EDE" stroke-width="1.6" fill="none"><path d="M226 128V158M222 134l4-6 4 6M222 152l4 6 4-6"/><path d="M226 182V212M222 188l4-6 4 6M222 206l4 6 4-6"/></g>
</svg>'''
pasos4 = '''<span class="ante">Se mide así</span><ol class="pasos">
<li>De pie.</li>
<li>La cinta, a media altura entre la última costilla y el hueso de la cadera.</li>
<li>La cinta recta, sin apretar y sin meter barriga.</li>
<li>Y siempre en el mismo sitio.</li></ol>
<p class="n" style="margin-top:8px">Al medirnos nosotros mismos solemos quitarnos entre uno y tres centímetros.</p>'''
SN = '<span class="sn"><span><span class="cb"></span> Sí</span><span><span class="cb"></span> No</span></span>'
cifra4 = f'''<div class="tj"><span class="ante">Tu cifra de hoy</span><table class="cifra"><tbody>
<tr><td><b>Mi cintura</b><span class="n">Fecha: {H} / {H} / {H}</span></td><td class="c">{HL} cm</td></tr>
<tr><td><b>Mi altura</b></td><td class="c">{HL} cm</td></tr>
<tr><td><b>La mitad de mi altura</b></td><td class="c">{HL} cm</td></tr>
<tr><td><b>¿Mi cintura llega al corte?</b><span class="n">102 cm o más en hombres, 88 cm o más en mujeres</span></td><td class="c">{SN}</td></tr>
<tr><td><b>¿Mi cintura mide menos de la mitad de mi altura?</b></td><td class="c">{SN}</td></tr>
</tbody></table></div>'''
P4 = pagina(4, '03', 'Para apuntar', 'Tu hoja de la cinta', 'En casa no tienes escáner, pero tienes una cinta métrica.', f'''
<div class="tj"><div class="con-ilu" style="grid-template-columns:1fr 52mm"><div>{pasos4}</div>{DIBUJO}</div></div>
{cifra4}
<div class="dos"><div class="tj borde m"><span class="ante">Los cortes de las guías</span><h3>102 cm en hombres y 88 cm en mujeres</h3><p class="n">Con su letra pequeña: esos cortes salen de población blanca, y sirven de aviso, no de diagnóstico.</p></div>
<div class="tj borde">{mini('mitad-altura', '<span class="ante">Una regla más fácil</span><h3>Que tu cintura mida menos de la mitad de tu altura</h3>')}<p class="n" style="margin-top:6px">Sale de una revisión de 78 estudios en 14 países.</p></div></div>
<p class="n" style="font-size:8.6pt;color:var(--gris);margin:0 2px">Si quieres ver la medición paso a paso, la tienes en el vídeo <a href="{YT_VISCERAL}">«Grasa visceral: cómo medirla en casa»</a>.</p>''', 'La cinta recta, sin apretar y sin meter barriga. Y siempre en el mismo sitio.', 'Tu hoja de la cinta', 'densa')

# ---------------------------------------------------------------- 5 · la parte de médico
def fila5(n, nombre, corte, unidad):
    return f'<tr><td><div class="fila"><span class="num">{n}</span><div><b>{nombre}</b><span class="n">{corte}</span></div></div></td><td class="c">{unidad}</td><td class="k"><span class="cb g"></span></td></tr>'
cinco = f'''<div class="tj"><table class="cinco"><thead><tr><th>Casilla y cuándo cuenta como alterada</th><th style="text-align:center">Mi cifra</th><th style="text-align:center">¿Alterada?</th></tr></thead><tbody>
{fila5(1, 'La cintura', '102 cm o más en hombres, 88 cm o más en mujeres', H + ' cm')}
{fila5(2, 'La tensión', '130 o más de máxima, o 85 o más de mínima', H + ' / ' + H)}
{fila5(3, 'El azúcar en ayunas', '100 mg/dL o más', H + ' mg/dL')}
{fila5(4, 'Los triglicéridos', '150 mg/dL o más', H + ' mg/dL')}
{fila5(5, 'El colesterol HDL, es decir, el bueno', 'Menos de 40 mg/dL en hombres, menos de 50 en mujeres', H + ' mg/dL')}
<tr class="tot"><td>Casillas alteradas</td><td class="c" colspan="2" style="width:auto;text-align:right;padding-right:14px;white-space:nowrap">{H} de 5</td></tr>
</tbody></table>
<p class="n" style="margin-top:7px">Tomar tratamiento para la tensión, el azúcar, los triglicéridos o el HDL también cuenta como casilla alterada. Los cortes de cintura dependen de cada población: estos son los que usan las guías estadounidenses.</p></div>'''
P5 = pagina(5, '04', 'La parte de médico', 'Si pasas de los cortes: cinco casillas', 'Si pasas de esos cortes, pide que te miren cuatro cosas más: la tensión, el azúcar en ayunas, los triglicéridos y el colesterol HDL.', f'''
{cinco}
<div class="tj noche">{con_ilu('<span class="ante">Con tres alteradas de las cinco</span><h3>Hablamos de síndrome metabólico</h3><p>Un conjunto de factores que suben el riesgo de infarto y de diabetes.</p><p class="n">Los cortes son los de la declaración conjunta de seis sociedades científicas, de 2009.</p>', 'cinco-metabolico', ancho='40mm')}</div>
<div class="tj borde r">{con_ilu('<span class="ante" style="color:var(--rojo)">Un aviso de médico</span><h3>Una barriga que crece en pocas semanas, que duele o que viene con pérdida de peso es otra cosa</h3><p>Y se consulta.</p>', 'medico', ancho='36mm')}</div>
<p class="n" style="font-size:7.8pt;color:var(--gris)">Información general, no una valoración individual. Esta hoja es para llevársela a tu médico, que es quien valora tus cifras. Si tienes una enfermedad o tomas medicación, coméntalo con él.</p>''', 'Con tres alteradas de las cinco hablamos de síndrome metabólico.', 'La parte de médico', 'densa')

# ---------------------------------------------------------------- 6 · los abdominales
abd = f'''<span class="ante">Un ensayo, es decir, un estudio donde un grupo hace algo y otro no</span>{chips('24 adultos sedentarios de 18 a 40 años', '6 semanas')}
<h3>Siete ejercicios de abdominales, cinco días por semana</h3><p>El otro grupo, nada. ¿Resultado? La grasa del abdomen y la cintura no cambiaron. Tenían unos abdominales más resistentes debajo de la misma grasa.</p>'''
P6 = pagina(6, '05', 'Lo que mucha gente prueba primero', '¿Y si hago abdominales todos los días?', 'Tiene su lógica. Es la pérdida de grasa localizada, es decir, quemar grasa justo donde trabajas. Y se ha puesto a prueba.', f'''
<div class="tj">{con_ilu(abd, 'abdominales', True)}</div>
<div class="dos"><div class="tj borde"><span class="ante">Otro ensayo</span>{chips('11 personas jóvenes', '3 meses')}<p>Entrenaron una sola pierna, con unas mil repeticiones por sesión. ¿Perdieron grasa? Sí, pero en los brazos y en el tronco. En la pierna que entrenaba, no.</p></div>
<div class="tj borde m"><span class="ante">La letra pequeña: uno que dice lo contrario</span>{chips('16 hombres con sobrepeso', 'Unos 43 años')}<p>Los que añadieron abdominales a la cinta de correr perdieron más grasa en el tronco que los que solo corrieron. Pero son dieciséis personas, y con sesiones de casi una hora, cuatro días por semana.</p></div></div>
<div class="tj borde"><span class="ante">Y con dieta</span>{chips('40 mujeres con sobrepeso u obesidad', '12 semanas')}<p>En otro ensayo, dieta con abdominales o dieta sin ellos: misma grasa abdominal y misma cintura.</p></div>
<div class="tj borde v"><span class="ante">Mi criterio</span><h3>Los abdominales te dan un abdomen más fuerte</h3><p>Pero yo no contaría con ellos para bajar la cintura.</p></div>''', 'Unos abdominales más resistentes debajo de la misma grasa.', 'Los abdominales')

# ---------------------------------------------------------------- 7 · aeróbico y fuerza
aer = f'''<span class="ante">Primer punto · El ejercicio aeróbico</span><h3>Andar rápido, bici o correr</h3>
{chips('116 ensayos de al menos 8 semanas', 'Casi 7.000 adultos con sobrepeso u obesidad', '46 años de media')}
<p>Por cada media hora más a la semana, la cintura bajaba medio centímetro. Y con 150 minutos a la semana la bajada ya era relevante para la salud.</p>'''
fue = f'''<span class="ante">Segundo punto · La fuerza</span><h3>Redujo la grasa corporal, y también la visceral</h3>
{chips('58 ensayos', 'Adultos sanos')}
<p>Con un matiz: en personas con sobrepeso, el efecto claro sobre la grasa visceral lo tiene el aeróbico, y la fuerza sola no llegó a demostrarlo. Por eso van las dos juntas.</p>'''
P7 = pagina(7, '06', 'Qué la baja de verdad', 'Aeróbico y fuerza', 'Tres cosas, y ninguna es un secreto. Aquí van las dos primeras.', f'''
<div class="tj borde m">{con_ilu(aer, 'aerobico')}</div>
<div class="dos"><div class="tj noche"><span class="ante">Media hora más a la semana</span><h3>Medio centímetro menos de cintura</h3><p class="n">De media, en esos 116 ensayos.</p></div>
<div class="tj noche"><span class="ante">Con 150 minutos a la semana</span><h3>Una bajada ya relevante para la salud</h3><p class="n">De intensidad moderada o vigorosa.</p></div></div>
<div class="tj borde m">{con_ilu(fue, 'fuerza-y-aerobico')}</div>
<div class="dos"><div class="tj borde v"><span class="ante">Mi caso</span><p>¿Te acuerdas de mis seis kilos? Los bajé cuando empecé en el gimnasio.</p></div>
<div class="tj borde"><span class="ante">Lo que piden las guías de la OMS</span><p>De 150 a 300 minutos a la semana de aeróbico moderado, y fuerza de forma regular.</p></div></div>''', 'El aeróbico y la fuerza van juntos.', 'Aeróbico y fuerza')

# ---------------------------------------------------------------- 8 · la comida y el dato que engaña
com = f'''<span class="ante">Tercer punto · La comida</span><h3>Comían casi el doble de lo que apuntaban</h3>
{chips('10 personas con obesidad')}
<p>Decían comer muy poco y no adelgazar. Les midieron el metabolismo y era normal. Y les midieron lo que comían de verdad: casi el doble de lo que apuntaban. Calcular a ojo lo que comemos se nos da mal.</p>'''
eng = f'''<span class="ante">Es un dato que engaña</span><h3>La báscula puede no moverse y la grasa de dentro estar bajando</h3>
<p>Un caso que veo mucho con mis atletas: alguien de cuarenta y tantos que a las ocho semanas no ha perdido ni un kilo. Sacamos la cinta y la cintura ha bajado.</p>
<p class="n">Es lo que sigo con ellos en <a href="{WEB}esencial.html">FBE Esencial</a>, mi aplicación de entrenamiento.</p>'''
P8 = pagina(8, '07', 'Qué la baja de verdad', 'La comida, y el dato que engaña', '«Pelayo, si yo casi no como.» Te creo. Y aun así te cuento un estudio.', f'''
<div class="tj borde m">{con_ilu(com, 'comida-apuntar')}</div>
<div class="tj noche"><span class="ante">¿Y qué pesa más, la dieta o el ejercicio?</span><h3>Las dos cosas bajaron la grasa visceral</h3><p>En 117 estudios con pruebas de imagen, en personas con sobrepeso u obesidad. La dieta movió más la báscula. Y el ejercicio bajó esa grasa un 6 % incluso sin perder peso.</p></div>
<div class="tj borde">{con_ilu(eng, 'bascula-quieta')}</div>
<div class="tj borde v">{mini('sueno', '<span class="ante">Y el sueño</span><h3>Dormir poco también cuenta</h3>')}<p style="margin-top:6px">En un ensayo con 12 adultos sanos sin obesidad, dormir cuatro horas durante catorce días llevó a comer más calorías y a ganar grasa abdominal, también visceral.</p></div>''', 'Lo que baja la barriga son los minutos de aeróbico, la fuerza y comer algo menos.', 'La comida')

# ---------------------------------------------------------------- 9 · el plan de la semana
DIAS = ['L', 'M', 'X', 'J', 'V', 'S', 'D']
def sem(k): return f'<tr><td>Semana {k}</td>' + ''.join('<td class="d"><span class="mn"></span><span class="cb"></span></td>' for _ in DIAS) + f'<td class="t">{H} min<br>{H} días</td></tr>'
plan = f'''<div class="tj"><span class="ante">Cuatro semanas, en una hoja</span>
<table class="plan"><thead><tr><th></th>{''.join(f"<th>{d}</th>" for d in DIAS)}<th>Total</th></tr></thead><tbody>{''.join(sem(k) for k in (1, 2, 3, 4))}</tbody></table>
<p class="n" style="margin-top:7px">En cada día: en la raya, tus minutos de aeróbico; en la casilla, una marca si ese día has hecho fuerza.</p></div>'''
cinta9 = f'''<div class="tj">{mini('cuatro-semanas', '<span class="ante">La cinta, cada cuatro semanas</span><h3>Hoy, y en las semanas 4, 8 y 12</h3>')}
<div class="cuatro"><div><b>Hoy</b>{HL} cm</div><div><b>Semana 4</b>{HL} cm</div><div><b>Semana 8</b>{HL} cm</div><div><b>Semana 12</b>{HL} cm</div></div>
<p class="n" style="margin-top:7px">Mi criterio: mídete cada cuatro semanas, siempre en el mismo sitio.</p></div>'''
P9 = pagina(9, '08', 'Para apuntar', 'El plan de la semana', 'Los minutos de aeróbico, los días de fuerza y una casilla para medirte la cintura cada cuatro semanas.', f'''
{plan}
{cinta9}
<div class="tres">
<div class="tj borde m"><span class="ante">Aeróbico</span><h3>150 minutos a la semana</h3><p class="n">Andar rápido, bici o correr. Repártelos como te venga bien: media hora cinco días suma 150.</p></div>
<div class="tj borde v"><span class="ante">Fuerza</span><h3>De forma regular</h3><p class="n">Si empiezas de cero, dos días a la semana: la rutina está en <a href="{YT_2D}">el vídeo de los dos días</a> y en su guía, <a href="{WEB}dosdias">fuerzabasadaenevidencia.com/dosdias</a>.</p></div>
<div class="tj borde"><span class="ante">Comida</span><h3>Comer algo menos</h3><p class="n">Y recuerda: calcular a ojo lo que comemos se nos da mal.</p></div>
</div>''', 'Una cinta métrica, la mitad de tu altura y ciento cincuenta minutos a la semana.', 'El plan de la semana', 'densa')

# ---------------------------------------------------------------- 10 · referencias
REFS = [
 ('Pontzer H, et al. Science. 2021;373:808-12.', '10.1126/science.abe5017', 'Observacional. 6.421 personas (64 % mujeres) de 29 países, de 8 días a 95 años. El gasto, ajustado por masa libre de grasa, se mantiene estable de los 20 a los 60; a partir de los 63 baja un 0,7 % al año.'),
 ('Mozaffarian D, et al. N Engl J Med. 2011;364:2392-404.', '10.1056/NEJMoa1014296', 'Tres cohortes. 120.877 adultos de EE. UU. sin obesidad. Ganancia media de 1,5 kg cada cuatro años, asociada a cambios en comida, actividad, alcohol, sueño y televisión.'),
 ('Kuk JL, et al. Ageing Res Rev. 2009;8:339-48.', '10.1016/j.arr.2009.06.001', 'Revisión. Con la edad aumenta sobre todo la grasa abdominal y visceral, también sin cambios de peso.'),
 ('Lovejoy JC, et al. Int J Obes. 2008;32:949-58.', '10.1038/ijo.2008.25', 'Seguimiento de cuatro años. 156 mujeres sanas. Todas ganaron grasa subcutánea; solo las que llegaron a la posmenopausia (51) aumentaron la visceral.'),
 ('Fox CS, et al. Circulation. 2007;116:39-48.', '10.1161/CIRCULATIONAHA.106.675355', 'Transversal (Framingham). 3.001 personas, 50 años de media, tomografía. La visceral se asocia con más fuerza con tensión, glucosa, triglicéridos y HDL.'),
 ('Ross R, et al. Nat Rev Endocrinol. 2020;16:177-89.', '10.1038/s41574-019-0310-7', 'Consenso de expertos. Dónde medir la cintura; los cortes de 102 y 88 cm salen de adultos blancos; al medirnos solos nos quitamos de 1 a 3 cm.'),
 ('Browning LM, et al. Nutr Res Rev. 2010;23:247-69.', '10.1017/S0954422410000144', 'Revisión sistemática. 78 estudios en 14 países. Límite medio del cociente cintura/altura: 0,5.'),
 ('Jayedi A, et al. BMJ. 2020;370:m3324.', '10.1136/bmj.m3324', 'Metaanálisis de 72 cohortes, 2.528.297 personas. Por cada 10 cm más de cintura, HR 1,11 (1,08 a 1,13) de muerte por cualquier causa.'),
 ('Alberti KGMM, et al. Circulation. 2009;120:1640-5.', '10.1161/CIRCULATIONAHA.109.192644', 'Declaración conjunta de seis sociedades. Tres criterios de cinco definen el síndrome metabólico. De aquí salen los cortes de la página 5.'),
 ('Vispute SS, et al. J Strength Cond Res. 2011;25:2559-64.', '10.1519/JSC.0b013e3181fb4a46', 'Ensayo aleatorizado. 24 adultos sedentarios de 18 a 40 años, seis semanas de abdominales frente a nada. Sin cambios en grasa abdominal ni en cintura.'),
 ('Ramírez-Campillo R, et al. J Strength Cond Res. 2013;27:2219-24.', '10.1519/JSC.0b013e31827e8681', 'Ensayo sin grupo control. 11 personas de 23 años, una pierna, 12 semanas. La grasa bajó en brazos y tronco, no en la pierna entrenada.'),
 ('Brobakken MF, et al. Physiol Rep. 2023;11:e15853.', '10.14814/phy2.15853', 'Ensayo aleatorizado pequeño. 16 hombres con sobrepeso, diez semanas. Con abdominales, 697 g menos de grasa del tronco; grasa total, parecida.'),
 ('Kordi R, et al. J Manipulative Physiol Ther. 2015;38:203-9.', '10.1016/j.jmpt.2014.12.004', 'Ensayo. 40 mujeres con sobrepeso u obesidad, 12 semanas. Dieta con o sin abdominales: misma grasa abdominal y misma cintura.'),
 ('Jayedi A, et al. JAMA Netw Open. 2024;7:e2452185.', '10.1001/jamanetworkopen.2024.52185', 'Metaanálisis de 116 ensayos, 6.880 adultos con sobrepeso u obesidad. Por cada 30 minutos semanales, 0,56 cm menos de cintura. Cambios relevantes a partir de 150 minutos.'),
 ('Wewege MA, et al. Sports Med. 2022;52:287-300.', '10.1007/s40279-021-01562-2', 'Metaanálisis de 58 ensayos en adultos sanos. La fuerza reduce el porcentaje de grasa y la grasa visceral.'),
 ('Ismail I, et al. Obes Rev. 2012;13:68-91.', '10.1111/j.1467-789X.2011.00931.x', 'Metaanálisis de 35 ensayos, adultos con sobrepeso u obesidad. Aeróbico: efecto sobre la grasa visceral. Fuerza sola: sin efecto significativo.'),
 ('Lichtman SW, et al. N Engl J Med. 1992;327:1893-8.', '10.1056/NEJM199212313272701', 'Estudio metabólico. 10 personas con obesidad. Declaraban un 47 % menos de lo que comían; gasto energético normal.'),
 ('Verheggen RJ, et al. Obes Rev. 2016;17:664-90.', '10.1111/obr.12406', 'Metaanálisis de 117 estudios, 4.815 personas. Sin pérdida de peso, el ejercicio se asocia a un 6,1 % menos de grasa visceral; la dieta, a un 1,1 %.'),
 ('Covassin N, et al. J Am Coll Cardiol. 2022;79:1254-65.', '10.1016/j.jacc.2022.01.038', 'Ensayo cruzado. 12 adultos sanos sin obesidad. Dormir cuatro horas catorce días: más calorías y más grasa abdominal, también visceral.'),
 ('Bull FC, et al. Br J Sports Med. 2020;54:1451-62.', '10.1136/bjsports-2020-102955', 'Guías de la OMS. De 150 a 300 minutos semanales de aeróbico moderado y fuerza de forma regular.'),
]
refs = ''.join(f'<div class="ref"><span>{k + 1}</span><div><p>{t} {DOI(d)}</p><p class="n">{n}</p></div></div>' for k, (t, d, n) in enumerate(REFS))
P10 = pagina(10, '', 'Referencias', 'Cada cifra, con su población y su fuente', 'Comprobadas en PubMed, diciembre de 2026. Toca el DOI para abrir el artículo. Cada referencia indica qué tipo de estudio es.', f'<div class="refs">{refs}</div>', '', 'Cada cifra, con su fuente', 'refs20')

# ---------------------------------------------------------------- 11 · cierre
c = ilu('cierre-cinta')
P11 = f'''<div class="pag cierre">{c or '<div class="hueco-ilu"></div>'}<p class="com">“</p>
<h2>Una cinta métrica, la mitad de tu altura y ciento cincuenta minutos a la semana.</h2>
<h2>No te voy a prometer un vientre plano, y menos en enero. Lo esperable, si lo mantienes unos meses, es una cintura con algún centímetro menos.</h2>
<h2 class="oro">Para la barriga, la cinta métrica te dice más que la báscula.</h2>
<p class="ante">Esta semana</p>
<div class="lista"><div><i></i>Mídete hoy y apunta tu cifra en la hoja de la página 4.</div><div><i></i>Si pasas de los cortes, lleva a tu médico las cinco casillas de la página 5.</div><div><i></i>Apunta tus minutos de aeróbico y tus días de fuerza en el plan de la página 9.</div><div><i></i>Dentro de cuatro semanas, vuelve a medirte.</div></div>
<p class="sig">Si quieres ver la medición paso a paso: <a href="{YT_VISCERAL}">el vídeo de la grasa visceral</a>. Fuerza Basada en Evidencia · guía del vídeo de la barriga a partir de los cuarenta.</p>
<div class="pie"><span class="m">{SVG}Fuerza Basada en Evidencia</span><span></span><b>{TOTAL}/{TOTAL}</b></div></div>'''

def html():
    CUERPO = re.sub(r'(\d) %', r'\1&nbsp;%', P1 + P2 + P3 + P4 + P5 + P6 + P7 + P8 + P9 + P10 + P11)
    f = base64.b64encode(open(RAIZ + 'img/archivo.woff2', 'rb').read()).decode()
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>La cinta y el plan de la semana</title><meta name="author" content="Pelayo Fernández Cidón">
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
