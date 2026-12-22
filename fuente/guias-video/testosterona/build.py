#!/usr/bin/env python3
"""Guía del vídeo del 31/1/2027, «La tabla de los botes y la hoja de la analítica» (testosterona después de los 40).
python3 build.py -> salida/guia-la-tabla-de-los-botes-y-la-hoja-de-la-analitica.html y .pdf
Mismas piezas y estilos que las guías de las cinco casillas, la cinta y la última serie (../guia/guia.css).
Las imágenes son opcionales: si existe img/<nombre>.(png|jpg|webp) se coloca; si no, el hueco se cierra solo.
GUIA_IMG=<carpeta> usa otra carpeta de imágenes (para probar que caben antes de tenerlas)."""
import asyncio, base64, io, os, re, sys
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.join(os.path.dirname(AQUI), 'guia')
RAIZ = '/home/claude/fbe-web/'
IMG = os.environ.get('GUIA_IMG', AQUI + '/img')
SAL = os.environ.get('GUIA_SAL', os.path.join(os.path.dirname(AQUI), 'salida')); NOMBRE = 'guia-la-tabla-de-los-botes-y-la-hoja-de-la-analitica'
LOBO = open(BASE + '/lobo.txt').read()
SVG = f'<svg viewBox="150 82 954 1092" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="{LOBO}"/></svg>'
TOTAL = 11
EXTRA = '''
.cuatro{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;margin-top:8px}
.cuatro div{background:var(--suave);border-radius:10px;padding:10px 12px;font-size:8.4pt;color:var(--gris);line-height:1.3}
.cuatro b{display:block;font-size:14pt;color:var(--marca);margin-bottom:3px;font-weight:800;letter-spacing:-.01em}
ul.letra{list-style:none;display:grid;gap:6px;margin-top:4px}
ul.letra li{position:relative;padding-left:15px}
ul.letra li::before{content:"";position:absolute;left:0;top:.52em;width:6px;height:6px;border-radius:50%;background:var(--marca)}
table.tabla3{font-size:8.5pt}
.pag.densa table.tabla3 td{padding:5px 8px;vertical-align:top;line-height:1.3}
table.tabla3 td:first-child{width:36mm;font-weight:800;font-size:9.3pt;color:var(--tinta)}
table.tabla3 td:first-child small{display:block;font-weight:400;font-size:7.4pt;color:var(--gris);font-style:italic}
table.tabla3 td.q{width:52mm;color:var(--gris);font-size:8pt;border-left:1px solid var(--linea)}
.pag.densa table.tabla3 tr.g td{background:var(--suave);padding:5px 9px;font-size:7.2pt;font-weight:800;letter-spacing:.08em;text-transform:uppercase;border-bottom:0;width:auto}
table.tabla3 tr.g.s td{background:#dff5ea;color:#04673a}table.tabla3 tr.g.d td{background:#fdeed2;color:#8a5200}table.tabla3 tr.g.h td{background:#ececf1;color:#4d4b5e}table.tabla3 tr.g.n td{background:var(--suave);color:var(--marca)}
table.tabla3 tr.g td span{font-weight:600;letter-spacing:0;text-transform:none;font-size:8pt;margin-left:6px}
.sint{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin-top:8px}
.sint div{background:var(--suave);border-radius:10px;padding:12px 13px;font-weight:700;font-size:10.6pt;line-height:1.25;display:flex;gap:9px;align-items:flex-start}
.sint div i{flex:none;font-style:normal;width:19px;height:19px;border-radius:50%;background:var(--marca);color:#fff;font-size:8pt;display:flex;align-items:center;justify-content:center;margin-top:1px}
.pide{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:8px 0}
.pide div{background:var(--suave);border-radius:10px;padding:10px 13px;font-weight:700;font-size:10.6pt;line-height:1.25}
.pide div small{display:block;font-size:7pt;letter-spacing:.07em;text-transform:uppercase;color:var(--marca);margin-bottom:2px}
table.ana th{text-align:center}table.ana th:first-child{text-align:left}
.pag.densa table.ana td{padding:11px 7px;text-align:center;border-left:1px solid var(--linea)}
.pag.densa table.ana td:first-child{border-left:0;text-align:left;font-weight:800;width:27mm}
table.ana .sn{display:inline-flex;gap:9px;font-weight:600;font-size:8.6pt}
table.ana .cb{width:12px;height:12px;border-width:1.6px;border-radius:3px;vertical-align:-2px}
table.val td:first-child{font-weight:800;width:47mm}table.val td.c{background:#faf9ff;border-left:1px solid var(--linea);width:55mm;font-weight:700}
table.val td.q{color:var(--gris);font-size:8.2pt;border-left:1px solid var(--linea)}
.marcas{display:grid;gap:7px;margin-top:6px}
.marcas div{display:flex;gap:9px;align-items:center;font-weight:700;font-size:9.8pt}
.sino{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin-top:8px}
.sino div{border-radius:10px;padding:10px 13px;font-size:9.8pt;line-height:1.32}
.sino div b{display:block;font-size:7pt;letter-spacing:.07em;text-transform:uppercase;margin-bottom:2px}
.sino .si{background:#dff5ea}.sino .si b{color:#04673a}.sino .no{background:#ececf1}.sino .no b{color:#4d4b5e}
.rojo-l.c5{grid-template-columns:repeat(5,1fr)}.rojo-l.c5 div{font-size:8.8pt;padding:10px 10px;line-height:1.25}
.apunta{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin-top:7px}
.apunta div{background:var(--suave);border-radius:10px;padding:9px 12px;font-size:8.6pt;color:var(--gris)}
.apunta b{display:block;color:var(--tinta);font-size:9.4pt;margin-bottom:7px}
.pag.refs20 .ref{padding:3.1px 0}.pag.refs20 .ref p{font-size:7.25pt;line-height:1.26}.pag.refs20 .ref p.n{font-size:6.85pt;margin-top:0}.pag.refs20 .refs{padding:4px 16px}
.mapa .tj{padding:11px 14px}.mapa .tj h3{font-size:11.6pt;margin-bottom:2px}.mapa b.k{display:inline-flex;width:19px;height:19px;border-radius:50%;background:var(--marca);color:#fff;font-size:8pt;align-items:center;justify-content:center;margin-bottom:6px}
.gr{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-bottom:4.5mm;align-items:stretch}.gr .tj{margin-bottom:0}.gr .col{display:grid;gap:4mm;align-content:start}.gr img.ilu{height:100%;object-fit:cover}
.caso{background:var(--suave);border:0}
.haz{background:#dff5ea;border-radius:10px;padding:8px 12px;margin-top:9px;font-weight:700;font-size:10pt;line-height:1.3}.haz b{display:block;font-size:6.8pt;letter-spacing:.07em;text-transform:uppercase;color:#04673a;margin-bottom:1px}.haz span{display:block;font-weight:400;font-size:8.4pt;color:var(--gris);margin-top:2px}
'''

def ilu(nombre, ancho=900, cls='ilu'):
    for ext in ('png', 'jpg', 'jpeg', 'webp'):
        r = f'{IMG}/{nombre}.{ext}'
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
H = '<span class="hueco c"></span>'; HL = '<span class="hueco"></span>'; HLL = '<span class="hueco l"></span>'
DOI = lambda d: f'<a href="https://doi.org/{d}">doi: {d}</a>'
WEB = 'https://fuerzabasadaenevidencia.com/'
AVISO = '<p class="n" style="font-size:7.8pt;color:var(--gris)">Información general, no una valoración individual. Si tienes una enfermedad o tomas medicación, coméntalo con tu médico.</p>'

# ---------------------------------------------------------------- 1 · portada
FICHAS = [('Sube', 'El peso', 'Si te sobra, y sobre todo cintura'), ('Sube', 'El sueño', 'Dormir poco te la quita'), ('Humo', 'El bote', 'Seis de cada diez ingredientes, sin un solo estudio'), ('No la sube', 'Entrenar', 'Y tampoco lo necesita'), ('La analítica', 'Dos, no una', 'Por la mañana y en ayunas')]
fichas = ''.join(f'<div class="ficha{" q5" if k == 4 else ""}"><small>{a}</small><span class="cb{" ok" if k < 2 else ""}"></span>{"<em>¿Y LA TUYA?</em>" if k == 4 else ""}<b>{b}</b><span class="q">{c}</span></div>' for k, (a, b, c) in enumerate(FICHAS))
INDICE = [('01', '¿Cuánto baja de verdad con los años?', 2), ('02', '¿Y entrenar la sube?', 3), ('03', '¿Qué llevan esos potenciadores?', 4), ('04', 'La tabla: sube, dudoso y humo', 5), ('05', '¿Qué la sube entonces? El peso y el sueño', 6), ('06', '¿Cuándo tiene sentido pedir la analítica?', 7), ('07', 'La hoja de la analítica, para llevar a tu médico', 8), ('08', 'Si hay diagnóstico: el tratamiento', 9)]
P1 = f'''<div class="pag portada"><div class="arr"><span class="mar">{SVG}Fuerza Basada en Evidencia</span><span class="gratis">Guía gratuita</span></div>
<div class="fichas">{fichas}</div>
<p class="ante">Guía del vídeo · Testosterona después de los 40</p>
<h1>La tabla de los botes y la hoja de la analítica</h1>
<p class="sub">Pasas de los cuarenta y te notas con menos fuerza, menos ganas y más barriga. Y todo lo que ves te dice que es la testosterona, y que hay un bote o un ejercicio que la sube. Qué es humo, qué la sube de verdad y cuándo tiene sentido pedir la analítica. Con la tabla de ingredientes y una hoja para llevar a tu médico.</p>
<div class="indice"><p>Dentro de esta guía · {TOTAL} páginas</p><ol>{''.join(f'<li><b>{a}</b>{b}<i>pág. {c}</i></li>' for a, b, c in INDICE)}</ol></div>
<p class="meta">Pelayo Fernández Cidón · médico internista y prescriptor de ejercicio físico · Evidencia comprobada en PubMed, diciembre de 2026</p>
<div class="pie"><span class="m">{SVG}Fuerza Basada en Evidencia</span><span></span><b>1/{TOTAL}</b></div></div>'''

# ---------------------------------------------------------------- 2 · cuánto baja
dato2 = '''<div class="tj noche"><div class="dato"><div><p class="cifra">1,6 %</p><p class="de">al año, de media, en la testosterona total</p></div>
<div><span class="ante">Un estudio de Massachusetts</span><h3>Siguió a más de mil cien hombres de cuarenta a setenta años durante siete a diez años</h3><p>La testosterona total les bajó, de media, un 1,6 % al año.</p></div></div></div>'''
goteo = '<span class="ante">La comparación</span><h3>Es como un depósito con un goteo pequeño</h3><p>De un año para otro no lo notas, y a los veinte años sí.</p>'
P2 = pagina(2, '01', 'La pregunta de fondo', '¿Cuánto baja de verdad la testosterona con los años?', 'Bastante menos de lo que sugiere el anuncio.', f'''
{dato2}
<div class="tj">{con_ilu(goteo, 'deposito-goteo', True)}</div>
<div class="tj borde">{mini('ico-goteo', '<span class="ante">Con su letra pequeña</span><h3>Es una media</h3>')}<p style="margin-top:6px">Los que seguían sanos y sin obesidad tenían varias de estas hormonas entre un 10 y un 15 % más altas.</p></div>
<p style="font-size:10.4pt;font-weight:700;margin:1mm 2px 3mm">En esta guía, 3 cosas sobre la testosterona después de los cuarenta:</p>
<div class="tres mapa"><div class="tj"><b class="k">1</b><h3>Qué es humo</h3><p class="n">Páginas 4 y 5</p></div><div class="tj"><b class="k">2</b><h3>Qué la sube de verdad</h3><p class="n">Página 6</p></div><div class="tj"><b class="k">3</b><h3>Cuándo tiene sentido pedir la analítica</h3><p class="n">Páginas 7 a 9</p></div></div>
<div class="dos"><div class="tj borde m"><span class="ante">Qué es la testosterona total</span><p>La que va unida a proteínas de la sangre más la que va libre. Es la primera que se pide en una analítica.</p></div>
<div class="tj borde m"><span class="ante">De dónde sale el 1,6 %</span><p>El 1,6 % sale de volver a medir a los mismos hombres años después, no de comparar a hombres de distintas edades en un solo día.</p></div></div>''', 'La testosterona total baja con los años, pero bastante menos de lo que sugiere el anuncio.', '¿Cuánto baja?')

# ---------------------------------------------------------------- 3 · entrenar
dato3 = '''<div class="tj noche"><div class="dato"><div><p class="cifra">Cero</p><p class="de">de efecto sobre la testosterona en reposo, que es la que te sale en una analítica normal</p></div>
<div><span class="ante">Un metaanálisis, es decir, un estudio que junta los resultados de varios ensayos</span><h3>Reunió once. En total, 421 hombres sanos y poco activos, de 19 a 75 años</h3><p>Entrenaron fuerza, resistencia o las dos cosas durante unas doce semanas. Y daba igual la edad.</p></div></div></div>'''
para_que = f'''<span class="ante">«Pelayo, ¿entonces para qué entreno?»</span><h3>Para lo mismo que antes</h3>{chips('49 hombres jóvenes que ya entrenaban', '12 semanas con pesas')}
<p>Les midieron la testosterona y otras hormonas en sangre, y ninguna predijo quién ganaba más masa muscular.</p><p class="n">Letra pequeña: eran sujetos jóvenes y con hormonas normales, no hombres con un déficit.</p>'''
matiz3 = '<div class="tj borde">' + mini('ico-gimnasio', '<span class="ante">Con un matiz</span><h3>Eran hombres con la testosterona normal</h3>') + '</div>'
asi3 = '<div class="tj borde v"><span class="ante">Así que</span><h3>Si el gimnasio no la sube, nos queda el bote</h3><p>Qué llevan los potenciadores, en la página siguiente.</p></div>'
g3 = ilu('entrenar-cero')
bloque3 = f'<div class="gr">{g3}<div class="col">{matiz3}{asi3}</div></div>' if g3 else f'<div class="dos" style="margin-bottom:4.5mm">{matiz3}{asi3}</div>'
P3 = pagina(3, '02', 'El gimnasio', '¿Y entrenar la sube?', 'Aquí viene un dato que a un canal de fuerza no le conviene nada.', f'''
{dato3}
<div class="tj"><span class="ante">El resultado no cambiaba según…</span><div class="pide" style="grid-template-columns:repeat(3,1fr);margin:6px 0 0"><div>El tipo de entrenamiento</div><div>La edad</div><div>El peso</div></div></div>
{bloque3}
<div class="tj">{con_ilu(para_que, 'para-que-entreno')}</div>''', 'Entrenar no te sube la testosterona, y tampoco lo necesita para darte músculo y fuerza.', '¿Entrenar la sube?')

# ---------------------------------------------------------------- 4 · los botes
botes = f'''<span class="ante">Analizaron los cincuenta primeros productos que les salieron</span><h3>Nueve de cada diez prometían subir la testosterona</h3>
<p>Llevaban, de media, ocho ingredientes cada uno. Y de cada ingrediente buscaron estudios en hombres.</p>'''
cuatro4 = '''<div class="cuatro"><div><b>6 de cada 10</b>ingredientes sin ni un solo estudio</div><div><b>1 de cada 4</b>con algún dato a favor</div><div><b>Más de la mitad</b>de esos, también con datos en contra</div><div><b>1 de cada 10</b>con datos de que la bajaba</div></div>'''
P4 = pagina(4, '03', 'Humo', '¿Qué llevan esos potenciadores?', 'Unos investigadores hicieron lo que haría cualquiera: escribir «potenciador de testosterona» en Google.', f'''
<div class="tj">{con_ilu(botes, 'cincuenta-botes')}{cuatro4}</div>
<p style="font-size:10.4pt;font-weight:700;margin:0 2px 3mm">¿Y los ingredientes con mejor fama? Vamos a dos.</p>
<div class="dos"><div class="tj borde">{mini('vitamina-d', '<span class="ante">La vitamina D</span><h3>La testosterona no se movió</h3>')}{chips('98 hombres sanos', '12 semanas')}<p>Un ensayo austriaco la comparó con placebo en hombres con la testosterona normal y la vitamina D más bien baja.</p></div>
<div class="tj borde">{mini('raiz', '<span class="ante">El tongkat ali</span><h3>Es de los mejor parados</h3>')}{chips('5 ensayos', '232 hombres')}<p>«Ya, Pelayo, pero a mi cuñado le funciona.» Puede ser: tiene un metaanálisis a favor.</p></div></div>
<div class="tj borde m" style="margin-top:3.2mm">{con_ilu('<span class="ante">Ahora, la letra pequeña del tongkat ali</span><ul class="letra"><li>Siete de los nueve estudios revisados usaban el mismo extracto comercial.</li><li>Había indicios de lo que conocemos como sesgo de publicación, es decir, de que los estudios que salen mal no llegan a publicarse.</li><li>El ensayo con más participantes se hizo con hombres de cincuenta a setenta años con la testosterona baja. A las doce semanas la tenían en torno a un 10 % más alta. Seguían en cifras bajas.</li></ul>', 'siete-de-nueve', ancho='38mm')}</div>
<div class="tj borde v">{mini('ico-bote', '<span class="ante">Mi criterio</span><h3>Con estos datos, yo no me gastaría el dinero en ninguno</h3>')}</div>''', 'Lo que más mueve tu testosterona no viene en un bote.', 'Los potenciadores', 'densa')

# ---------------------------------------------------------------- 5 · la tabla
def fila(que, frase, quien, lat=''): return f'<tr><td>{que}{f"<small>{lat}</small>" if lat else ""}</td><td>{frase}</td><td class="q">{quien}</td></tr>'
def grupo(c, t, s): return f'<tr class="g {c}"><td colspan="3">{t}<span>{s}</span></td></tr>'
tabla5 = f'''<div class="tj"><table class="tabla3"><thead><tr><th>Qué</th><th>En una frase</th><th>En quién se ha medido</th></tr></thead><tbody>
{grupo('s', 'Sube', 'Lo que tiene datos a favor')}
{fila('Perder peso, si te sobra', 'En hombres con obesidad que perdían peso, la testosterona subió, y cuanto más peso perdían, más subía.', 'Metaanálisis de 24 estudios, con dieta o con cirugía. Si estás en tu peso, esto no va contigo.')}
{fila('Dormir lo suficiente', 'Dormir poco la baja: una semana a cinco horas por noche la bajó entre un 10 y un 15 %.', '10 hombres sanos de 24 años de media. No enseña que dormir de más la suba.')}
{fila('Tratamiento con testosterona', 'Es un tratamiento médico. Solo con síntomas y dos analíticas bajas, y lo pauta y lo vigila su médico.', 'Lo que mejora y lo que no, en la página 9.')}
{grupo('d', 'Dudoso', 'Hay ensayos a favor, pequeños y heterogéneos, y la subida medida es modesta')}
{fila('Tongkat ali', 'Un metaanálisis a favor, con resultados muy dispares entre estudios e indicios de sesgo de publicación. En hombres sanos, el subgrupo no fue significativo.', '5 ensayos, 232 hombres. Siete de los nueve estudios revisados, con el mismo extracto comercial.', 'Eurycoma longifolia')}
{fila('Ashwagandha', 'Una revisión la deja como «posiblemente eficaz» en hombres sanos y otra le ve efecto positivo.', 'Revisión de 52 estudios y revisión de 32 ensayos con hierbas.', 'Withania somnifera')}
{fila('Fenogreco', 'Efecto positivo en esa revisión de 32 ensayos. Contando todas las hierbas, solo 9 de los 32 vieron una subida significativa y solo 6 tenían riesgo de sesgo bajo.', '16 de los 32 ensayos, en hombres de menos de 40 años.')}
{grupo('h', 'Humo', 'Sin datos, o sin efecto frente a placebo')}
{fila('Vitamina D, si tu testosterona es normal', 'Sin efecto sobre la testosterona total.', '98 hombres sanos con la vitamina D más bien baja, 12 semanas.')}
{fila('Zinc, salvo que te falte zinc', 'El déficit de zinc baja la testosterona y suplementarlo la mejora; el efecto depende del nivel de partida.', 'Revisión de 38 estudios: 30 en animales y 8 clínicos.')}
{fila('Tribulus, creatina, ácido D-aspártico, maca e isoflavonas', 'Están entre las 27 sustancias de una revisión de 52 estudios. La mayoría no la sube frente a placebo, y ninguna de estas figura entre sus excepciones.', 'Solo están cubiertas dentro de esa revisión, no cada una con la suya.')}
{fila('Los «potenciadores» de mezcla', 'Nueve de cada diez prometen subirla. De seis de cada diez de sus ingredientes no había ni un solo estudio en hombres.', '50 productos encontrados en Google, con 109 ingredientes distintos.')}
{grupo('n', 'No la sube, y no es humo', '')}
{fila('Entrenar', 'No sube la testosterona en reposo. Tampoco lo necesita para darte músculo y fuerza.', '11 ensayos, 421 hombres sanos y poco activos de 19 a 75 años.')}
</tbody></table>
<p class="n" style="margin-top:6px;font-size:8.2pt"><b style="color:var(--rojo)">Ojo con las dosis:</b> trece de los cincuenta productos superaban el máximo tolerable de zinc, de vitamina B3 o de magnesio. <b style="color:var(--tinta)">Cómo leerla:</b> esta tabla solo mira la testosterona. Que algo no la suba no dice nada de sus otros usos.</p></div>'''
P5 = pagina(5, '04', 'Para consultar', 'La tabla: sube, dudoso y humo', 'La lista completa, ingrediente por ingrediente y en tres columnas.', f'''
{tabla5}''', 'Mi criterio: con estos datos, yo no me gastaría el dinero en ninguno.', 'La tabla', 'densa')

# ---------------------------------------------------------------- 6 · lo que sube
peso6 = f'''<span class="ante">La primera es el peso</span>{chips('Más de 3.000 hombres europeos', 'De 40 a 79 años')}
<p>Se comparó a los que tenían obesidad, es decir, un índice de masa corporal de treinta o más, con los de peso normal. Los primeros tenían la testosterona total claramente más baja.</p>
<p class="n">Ojo al verbo: se asociaba. Una foto de un momento no demuestra qué causa qué.</p>'''
prob6 = f'''<span class="ante">Por eso importa lo que se ha probado después</span>{chips('Metaanálisis', '24 estudios', 'Hombres con obesidad')}
<h3>Perdían peso, con dieta o con cirugía, y la testosterona subió. Cuanto más peso perdían, más subía</h3>
<p class="n">Con un matiz: eran hombres con obesidad. Si estás en tu peso, esto no va contigo.</p>'''
sueno6 = f'''<span class="ante">La segunda es dormir</span>{chips('10 hombres sanos', '24 años de media', 'Una semana a 5 horas por noche')}
<h3>Su testosterona durante el día bajó entre un 10 y un 15 %</h3>
<p>¿Recuerdas el goteo de la edad? Una semana durmiendo poco se llevó lo que el goteo tarda varios años en llevarse.</p>
<p class="n">Con su letra pequeña: eran diez sujetos, jóvenes, y una sola semana. Lo que enseña es que dormir poco te la quita, no que dormir de más te la suba.</p>'''
caso6 = f'''<span class="ante">Un caso que veo con mis atletas</span><p>Un hombre de cuarenta y tantos que llega preguntando por la testosterona. Duerme poco y ha cogido peso en los últimos años. Empezamos por ahí y por dos días de fuerza a la semana.</p>
<p class="n">Es el tipo de plan que llevo en <a href="{WEB}esencial.html">FBE Esencial</a>, mi aplicación de entrenamiento.</p>'''
haz_p = f'<div class="haz"><b>¿Qué haces con esto?</b>Si te sobra peso, y sobre todo cintura, ese es tu primer objetivo. <span>Cómo medirla y cómo bajarla lo tienes en el vídeo de la barriga y en su guía: <a href="{WEB}cintura">fuerzabasadaenevidencia.com/cintura</a></span></div>'
haz_s = '<div class="haz"><b>¿Qué haces con esto?</b>Si entre semana duermes cinco o seis horas, antes de mirar suplementos mira a qué hora te acuestas.</div>'
P6 = pagina(6, '05', 'Lo que sube', '¿Qué la sube entonces?', 'Dos cosas, y bastante menos emocionantes que un bote.', f'''
<div class="tj borde m">{con_ilu(peso6, 'foto-de-un-momento', ancho='32mm')}
<div style="border-top:1px solid var(--linea);margin-top:8px;padding-top:8px">{con_ilu(prob6, 'peso-baja-sube', ancho='32mm')}</div>{haz_p}</div>
<div class="tj borde">{con_ilu(sueno6, 'dormir-poco', ancho='32mm')}{haz_s}</div>
<div class="tj"><span class="ante">Tu punto de partida</span><div class="apunta" style="margin-top:2px"><div><b>Mi cintura hoy</b>{HL} cm</div><div><b>Entre semana duermo</b>{HL} horas</div><div><b>Me acuesto a las</b>{HL}</div></div></div>
<div class="tj caso">{con_ilu(caso6, 'peso-sueno-fuerza', ancho='30mm')}</div>''', 'Si cuidas el peso y el sueño y aun así algo no va bien, ya no hablamos de hábitos. Hablamos de consulta.', 'Lo que sube', 'densa')

# ---------------------------------------------------------------- 7 · cuándo pedir la analítica
sint7 = '''<span class="ante">En más de tres mil hombres de ese mismo estudio europeo se miró qué síntomas iban de la mano de la testosterona baja</span>
<h3>Los únicos que formaban un cuadro propio eran tres, y los tres sexuales</h3>'''
cien7 = ilu('dos-de-cien', 400, 'm')
dato7 = f'''<div class="tj noche"><div class="dato"{' style="grid-template-columns:52mm 1fr 25mm"' if cien7 else ''}><div><p class="cifra" style="font-size:31pt;white-space:nowrap">2 de 100</p><p class="de">cumplían criterios así de estrictos</p></div>
<div><span class="ante">¿A cuántos les pasa?</span><h3>En casi tres mil hombres europeos de esas mismas edades, los cumplían dos de cada cien</h3></div>{cien7.replace('class="m"', 'class="m" style="width:25mm;height:25mm;border-radius:10px;object-fit:cover;display:block"')}</div></div>'''
P7 = pagina(7, '06', 'La parte de médico', '¿Cuándo tiene sentido pedir la analítica?', 'Ahora, la parte de médico.', f'''
<div class="tj">{con_ilu(sint7, 'tres-sintomas', ancho='32mm')}
<div class="sint"><div><i>1</i>Menos erecciones por la mañana</div><div><i>2</i>Menos deseo sexual</div><div><i>3</i>Disfunción eréctil</div></div>
<p class="n" style="margin-top:8px">El cansancio y el ánimo bajo se relacionaban algo, pero no formaban un cuadro propio.</p></div>
<div class="tj borde">{mini('ico-analitica', '<span class="ante">Así que</span><h3>Estar cansado, por sí solo, no señala a la testosterona</h3>')}</div>
<div class="tj">{con_ilu('<span class="ante">¿Y cómo se diagnostica?</span><h3>La guía de la Sociedad de Endocrinología de Estados Unidos pide dos cosas a la vez</h3>', 'dos-analiticas', ancho='32mm')}
<div class="pide"><div><small>Una</small>Síntomas compatibles</div><div><small>Y dos</small>Una testosterona baja de forma clara y repetida</div></div>
<p>La analítica se hace por la mañana y en ayunas, y si sale baja se repite otro día. Eso es un déficit de testosterona, lo que conocemos como hipogonadismo.</p></div>
{dato7}''', 'Sin síntomas y sin dos analíticas bajas, no hay déficit que tratar.', '¿Cuándo pedirla?')

# ---------------------------------------------------------------- 8 · la hoja de la analítica
SN = f'<span class="sn"><span><span class="cb"></span> Sí</span><span><span class="cb"></span> No</span></span>'
def fila_a(t): return f'<tr><td>{t}</td><td>{HL}</td><td>{HL}</td><td>{SN}</td><td>{HL}</td><td>{HLL}</td></tr>'
hoja8 = f'''<div class="tj">{mini('hoja-analitica', '<span class="ante">Mis analíticas</span><p>Por la mañana y en ayunas. Si la primera sale baja, se repite otro día.</p>')}
<table class="ana" style="margin-top:7px"><thead><tr><th></th><th>Fecha</th><th>Hora de la extracción</th><th>¿En ayunas?</th><th>Testosterona total, con su unidad</th><th>Rango de referencia de mi laboratorio</th></tr></thead><tbody>{fila_a('Primera')}{fila_a('Segunda, otro día')}</tbody></table>
<p class="n" style="margin-top:6px">Testosterona libre, si me la piden: {HL} · Rango de mi laboratorio: {HLL}</p></div>'''
sint8 = f'''<div class="tj"><span class="ante">Mis síntomas · Los tres que formaban un cuadro propio</span>
<div class="marcas"><div><span class="cb"></span>Menos erecciones por la mañana</div><div><span class="cb"></span>Menos deseo sexual</div><div><span class="cb"></span>Disfunción eréctil</div></div>
<p class="n" style="margin-top:7px">Desde cuándo: {HLL}</p></div>'''
mira8 = '''<div class="tj"><span class="ante">Qué se mira · Guía de la Sociedad de Endocrinología de Estados Unidos</span><ol class="pasos">
<li>La testosterona total, por la mañana y en ayunas, con un método fiable.</li>
<li>Si sale baja, se repite otro día para confirmarla.</li>
<li>La testosterona libre, si la total roza el límite inferior de lo normal o hay algo que altera la proteína que la transporta.</li>
<li>Si se confirma el déficit, tu médico busca la causa.</li></ol></div>'''
val8 = '''<div class="tj"><span class="ante">Entre qué valores se considera normal</span>
<table class="val"><tbody>
<tr><td>Rango de referencia armonizado<span class="n">Testosterona total</span></td><td class="c">264 a 916 ng/dl</td><td class="q">Hombres sanos y sin obesidad de 19 a 39 años, de cuatro cohortes de Estados Unidos y Europa con 9.054 hombres. Son los percentiles 2,5 y 97,5.</td></tr>
<tr><td>Criterio europeo de déficit de inicio tardío<span class="n">Total y libre, las dos</span></td><td class="c">Total menor de 11 nmol/l (3,2 ng/ml) y libre menor de 220 pmol/l (64 pg/ml)</td><td class="q">Junto con al menos tres síntomas sexuales. 3.369 hombres de 40 a 79 años de ocho centros europeos.</td></tr>
</tbody></table>
<p class="n" style="margin-top:6px">Unidades: 1 ng/ml son 100 ng/dl, y 1 nmol/l son unos 28,8 ng/dl. Con esa cuenta, 264 a 916 ng/dl son unos 9,2 a 31,8 nmol/l. El rango armonizado vale para métodos calibrados con el de referencia: parte de la diferencia entre laboratorios se debe al método de medida, así que apunta también el rango que dé tu informe.</p></div>'''
P8 = pagina(8, '07', 'Para llevar a tu médico', 'La hoja de la analítica', 'Qué se mira en la analítica y entre qué valores se considera normal.', f'''
<div class="dos" style="grid-template-columns:1fr 1.25fr;margin-bottom:3.2mm">{sint8}{mira8}</div>
{hoja8}
{val8}
<p class="n" style="font-size:7.8pt;color:var(--gris)">Esta hoja ordena los datos antes de la consulta. No sirve para diagnosticarte: el diagnóstico y el tratamiento son cosa de tu médico.</p>''', 'La analítica se hace por la mañana y en ayunas, y si sale baja se repite otro día.', 'La hoja de la analítica', 'densa')

# ---------------------------------------------------------------- 9 · el tratamiento
trat9 = f'''<span class="ante">Lo que mejora y lo que no</span>{chips('790 hombres de 65 años o más', 'Testosterona baja y síntomas', 'Un año de tratamiento o de placebo')}
<div class="sino"><div class="si"><b>Mejoró</b>De forma moderada la función sexual y un poco el ánimo.</div><div class="no"><b>No mejoró</b>La vitalidad ni la distancia que caminaban.</div></div>'''
seg9 = f'''<span class="ante">Y sobre la seguridad</span>{chips('Más de 5.000 hombres', 'Hipogonadismo y riesgo cardiovascular alto')}
<p>No hubo más infartos ni ictus que con placebo. Sí hubo más fibrilación auricular, que es una arritmia, más embolias de pulmón y más daño renal agudo.</p>
<p class="n">Lo financió el fabricante del gel, entre otros, y prefiero decírtelo.</p>'''
P9 = pagina(9, '08', 'La parte de médico', 'Si hay diagnóstico: el tratamiento', '¿Y el hombre al que sí se lo diagnostican? Ahí hay tratamiento con testosterona, y lo pauta y lo vigila su médico.', f'''
<div class="tj">{con_ilu(trat9, 'gel-receta', ancho='38mm')}</div>
<div class="tj borde">{con_ilu(seg9, 'medico', ancho='34mm')}</div>
<div class="tj borde r"><span class="ante" style="color:var(--rojo)">La guía recomienda no empezarlo…</span>
<div class="rojo-l c5"><div>En un hombre que quiere tener hijos pronto</div><div>Con cáncer de próstata o de mama</div><div>Con el hematocrito alto</div><div>Con apnea del sueño grave sin tratar</div><div>Con un infarto o un ictus en los últimos seis meses</div></div>
<p class="n" style="margin-top:8px">Entre otras situaciones que valora tu médico.</p></div>
<div class="tj noche">{mini('paquete', '<span class="ante">Un aviso de médico</span><h3>La testosterona que se compra por internet o se consigue en un gimnasio no es este tratamiento</h3><p>No lleva diagnóstico ni seguimiento.</p>')}</div>
{AVISO}''', 'Sin síntomas y sin dos analíticas bajas, no hay déficit que tratar. Y entonces toca volver a las dos cosas de antes.', 'El tratamiento')

# ---------------------------------------------------------------- 10 · referencias
REFS = [
 ('Feldman HA, et al. J Clin Endocrinol Metab. 2002;87(2):589-98.', '10.1210/jcem.87.2.8201', 'Cohorte con seguimiento. 1.709 hombres de 40 a 70 años; 1.156 seguidos de 7 a 10 años. Dentro de cada hombre, la total bajó un 1,6 % al año. Estar sano (sin enfermedad crónica, medicación, obesidad ni exceso de alcohol) sumaba un 10 a 15 % a varios andrógenos.'),
 ('Potter NJ, et al. J Strength Cond Res. 2021;35(12):3521-8.', '10.1519/JSC.0000000000004146', 'Metaanálisis de 11 ensayos. 421 hombres sanos y poco activos de 19 a 75 años; 12 semanas de mediana. Efecto nulo sobre la testosterona en reposo (diferencia estandarizada 0,00; IC 95 %: -0,20 a 0,20), sin diferencias por tipo de entrenamiento, edad ni peso.'),
 ('Morton RW, et al. Front Physiol. 2018;9:1373.', '10.3389/fphys.2018.01373', 'Estudio de intervención, análisis de asociación. 49 hombres jóvenes ya entrenados, 12 semanas de fuerza. Ninguna hormona en sangre predijo la ganancia de masa muscular.'),
 ('Clemesha CG, Thaker H, Samplaski MK. World J Mens Health. 2020;38(1):115-22.', '10.5534/wjmh.190043', 'Análisis de mercado y revisión. 50 suplementos, 109 ingredientes distintos, 8,3 de media por producto. El 90 % prometía subirla. Ingredientes con datos de subida: 24,8 %; de bajada: 10,1 %; sin ningún dato: 61,5 %. Trece productos superaban el máximo tolerable de zinc, vitamina B3 o magnesio.'),
 ('Lerchbaum E, et al. J Clin Endocrinol Metab. 2017;102(11):4292-302.', '10.1210/jc.2017-01428', 'Ensayo aleatorizado doble ciego. 98 hombres sanos de 39 años de media, con testosterona normal y vitamina D por debajo de 75 nmol/l; 12 semanas. Sin efecto sobre la testosterona total.'),
 ('Leisegang K, et al. Medicina (Kaunas). 2022;58(8):1047.', '10.3390/medicina58081047', 'Metaanálisis de ensayos pequeños. Cinco ensayos, 232 hombres. Subida significativa en conjunto, con resultados muy dispares (I² del 87 %) e indicios de sesgo de publicación; en hombres sanos, sin significación. Siete de los nueve estudios, con el mismo extracto comercial. En el ensayo más grande, hombres de 50 a 70 años pasaron de unos 190 o 200 ng/dl a 204 y 225 en 12 semanas.'),
 ('Morgado A, et al. Int J Impot Res. 2024;36(4):348-64.', '10.1038/s41443-023-00763-9', 'Revisión sistemática. 52 estudios y 27 sustancias. La mayoría no sube la testosterona total frente a placebo. Excepciones: HMB y betaína, en deportistas; «posiblemente eficaces», tongkat ali y ashwagandha en hombres sanos, y tongkat ali y dos extractos comerciales en hombres con déficit.'),
 ('Te L, et al. J Trace Elem Med Biol. 2023;76:127124.', '10.1016/j.jtemb.2022.127124', 'Revisión sistemática. 38 estudios: 30 en animales y 8 clínicos. El déficit de zinc baja la testosterona y suplementar la mejora; el efecto depende del nivel de partida, de la dosis y de la duración.'),
 ('Smith SJ, et al. Adv Nutr. 2021;12(3):744-65.', '10.1093/advances/nmaa134', 'Revisión sistemática de ensayos. 32 ensayos y 13 hierbas. Fenogreco y ashwagandha con efecto positivo. 9 de 32 con subida significativa, 6 de 32 con riesgo de sesgo bajo y 16 de 32 en hombres de menos de 40 años.'),
 ('Wu FC, et al. J Clin Endocrinol Metab. 2008;93(7):2737-45.', '10.1210/jc.2007-1972', 'Asociación, corte transversal (estudio europeo EMAS). 3.200 hombres de 40 a 79 años. Con IMC de 30 o más, testosterona total 5,09 nmol/l más baja que con IMC menor de 25; con sobrepeso, 2,32 nmol/l más baja.'),
 ('Corona G, et al. Eur J Endocrinol. 2013;168(6):829-43.', '10.1530/EJE-12-0955', 'Metaanálisis de 24 estudios en hombres con obesidad. La testosterona total subió con dieta hipocalórica y más con cirugía bariátrica. El grado de pérdida de peso fue el mejor predictor de la subida.'),
 ('Camacho EM, et al. Eur J Endocrinol. 2013;168(3):445-55.', '10.1530/EJE-12-0890', 'Asociación, seguimiento (EMAS). 2.736 hombres, 4,4 años. Perder peso se asoció a una subida proporcional de la testosterona y ganar peso a una bajada. Los cambios en actividad física no se asociaron a cambios hormonales.'),
 ('Leproult R, Van Cauter E. JAMA. 2011;305(21):2173-4.', '10.1001/jama.2011.710', 'Experimento pequeño; cada sujeto es su propio control. 10 hombres sanos de 24 años de media, en laboratorio. Ocho noches de cinco horas frente a noches de diez: 16,5 frente a 18,4 nmol/l durante el día.'),
 ('Wu FC, et al. N Engl J Med. 2010;363(2):123-35.', '10.1056/NEJMoa0911101', 'Asociación, corte transversal (EMAS). 3.369 hombres de 40 a 79 años. Solo tres síntomas sexuales formaban síndrome con la testosterona baja. Criterio: al menos tres síntomas sexuales, total menor de 11 nmol/l y libre menor de 220 pmol/l.'),
 ('Bhasin S, et al. J Clin Endocrinol Metab. 2018;103(5):1715-44.', '10.1210/jc.2018-00229', 'Guía de práctica clínica (Endocrine Society). Diagnóstico solo con síntomas y signos compatibles y testosterona baja de forma inequívoca y repetida; total por la mañana y en ayunas. Recomienda no iniciar el tratamiento si se planea tener hijos pronto, entre otras situaciones.'),
 ('Tajar A, et al. J Clin Endocrinol Metab. 2012;97(5):1508-16.', '10.1210/jc.2011-2513', 'Asociación, corte transversal (EMAS). 2.966 hombres de 40 a 79 años. 63 (2,1 %) cumplían los criterios de hipogonadismo de inicio tardío.'),
 ('Travison TG, et al. J Clin Endocrinol Metab. 2017;102(4):1161-73.', '10.1210/jc.2016-2935', 'Cohortes, valores de referencia. 9.054 hombres de cuatro cohortes. Rango armonizado en hombres sanos sin obesidad de 19 a 39 años: 264 a 916 ng/dl (percentiles 2,5 y 97,5).'),
 ('Snyder PJ, et al. N Engl J Med. 2016;374(7):611-24.', '10.1056/NEJMoa1506119', 'Ensayo aleatorizado. 790 hombres de 65 años o más con testosterona menor de 275 ng/dl y síntomas; gel un año frente a placebo. Beneficio moderado en función sexual y algo en ánimo; ninguno en vitalidad ni en distancia caminada.'),
 ('Lincoff AM, et al. N Engl J Med. 2023;389(2):107-17.', '10.1056/NEJMoa2215025', 'Ensayo aleatorizado de no inferioridad. 5.246 hombres de 45 a 80 años con hipogonadismo y riesgo cardiovascular alto. Eventos cardiovasculares mayores: 7,0 % frente a 7,3 %. Más fibrilación auricular, daño renal agudo y embolia pulmonar con testosterona. Financiado por AbbVie y otros.'),
]
refs = ''.join(f'<div class="ref"><span>{k + 1}</span><div><p>{t} {DOI(d)}</p><p class="n">{n}</p></div></div>' for k, (t, d, n) in enumerate(REFS))
P10 = pagina(10, '', 'Referencias', 'Cada cifra, con su población y su fuente', 'Comprobadas en PubMed, diciembre de 2026. Toca el DOI para abrir el artículo. Leídos enteros, los números 4, 6 y 13; del resto, el resumen.', f'<div class="refs">{refs}</div>', '', 'Cada cifra, con su fuente', 'refs20')

# ---------------------------------------------------------------- 11 · cierre
c = ilu('cierre-testosterona')
P11 = f'''<div class="pag cierre">{c or '<div class="hueco-ilu"></div>'}<p class="com">“</p>
<h2>Dos cosas que la suben, el peso y el sueño. Un bote que no. Y dos analíticas antes de hablar de tratamiento.</h2>
<h2>Perder peso y dormir mejor no te garantizan una cifra en la analítica, y no te la voy a prometer.</h2>
<h2 class="oro">Lo que más mueve tu testosterona no viene en un bote.</h2>
<p class="ante">Esta semana</p>
<div class="lista"><div><i></i>Si te sobra peso, y sobre todo cintura, mídela: ese es tu primer objetivo (página 6).</div><div><i></i>Si entre semana duermes cinco o seis horas, mira a qué hora te acuestas.</div><div><i></i>Antes de comprar un bote, búscalo en la tabla (página 5).</div><div><i></i>Si te reconoces en los síntomas de la página 7, lleva a tu médico la hoja de la página 8.</div></div>
<p class="sig">Si lo tuyo es la cintura, el siguiente paso lo tienes en el vídeo de la barriga y en su guía: <a href="{WEB}cintura">fuerzabasadaenevidencia.com/cintura</a>. Fuerza Basada en Evidencia · guía del vídeo de la testosterona después de los cuarenta.</p>
<div class="pie"><span class="m">{SVG}Fuerza Basada en Evidencia</span><span></span><b>{TOTAL}/{TOTAL}</b></div></div>'''


def html():
    CUERPO = re.sub(r'(\d) %', r'\1&nbsp;%', P1 + P2 + P3 + P4 + P5 + P6 + P7 + P8 + P9 + P10 + P11)
    f = base64.b64encode(open(RAIZ + 'img/archivo.woff2', 'rb').read()).decode()
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>La tabla de los botes y la hoja de la analítica</title><meta name="author" content="Pelayo Fernández Cidón">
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
