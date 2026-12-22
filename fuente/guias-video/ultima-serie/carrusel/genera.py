#!/usr/bin/env python3
"""Las diez diapositivas del carrusel «Ganar músculo después de los 50» (vídeo del 24/1/2027) (.dc.html del lienzo de Design) y vista previa local.
python3 genera.py          -> escribe las diez de project/*.dc.html, con el objeto de arcilla de cada una (si aún no hay imagen, una cifra grande en su hueco)
python3 genera.py ver      -> además, png/NN.png de las diez con las letras reales y aviso de lo que se sale."""
import asyncio, base64, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); P = AQUI + '/project/'
LOBO_B = '/_blob/566b78cd4c510c1dab33edd47488ad57'; LOBO_M = '/_blob/9589543cef864e19400fcd0909b1021c'
V = '#6B21A8'; V2 = '#3F1070'; LILA = '#E9DDFB'; TINTA = '#131118'
CHECK = lambda px, col: f'<svg aria-hidden="true" width="{px}" height="{px}" viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 12.5l5 5 10-11"/></svg>'
FLECHA = lambda col: f'<svg aria-hidden="true" width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'

def doc(titulo, raiz):
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{titulo}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800;900&display=swap" rel="stylesheet">
<style>
body{{margin:0}}
</style>
</helmet>
{raiz}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":1350}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''

# IMG: diapositiva -> /_blob/<id> del objeto recortado (teselas.py + upload_asset). Sin imagen, en su hueco va la cifra de CIFRA.
IMG = {}
if os.path.exists(AQUI + '/blobs.json'): IMG = json.load(open(AQUI + '/blobs.json'))
FONDO = {}
if os.path.exists(AQUI + '/teselas/datos.json'): FONDO = {k: v['fondo'] for k, v in json.load(open(AQUI + '/teselas/datos.json')).items()}
CIFRA = {'01': '50', '02': '1.328', '03': '80 · 20', '04': '80 a 100', '05': 'fuerza', '06': '451', '07': '½', '08': '6 a 12', '09': '⅓ kg', '10': 'PDF'}
RAIZ = lambda fondo, color: f'width: 1080px; height: 1350px; box-sizing: border-box; padding: 64px 64px 54px; display: flex; flex-direction: column; background: {fondo}; color: {color}; font-family: Archivo, Arial, sans-serif; white-space: nowrap; position: relative; overflow: hidden'
ANILLO = '<div aria-hidden="true" style="position: absolute; right: -230px; top: -230px; width: 720px; height: 720px; border-radius: 50%; border: 90px solid rgba(255,255,255,0.06)"></div>'

def cabecera(n, oscuro=False):
    a, b, c = (LOBO_B, '#FFFFFF', f'color: {LILA}; background: rgba(255,255,255,0.12)') if oscuro else (LOBO_M, V2, f'color: {V2}; background: rgba(107,33,168,0.12)')
    return f"""<div style="display: flex; align-items: center; justify-content: space-between; position: relative">
<div style="display: flex; align-items: center; gap: 16px; font-size: 26px; font-weight: 700; color: {b}"><img src="{a}" alt="" style="width: 40px; height: 46px">Fuerza Basada en Evidencia</div>
<div style="font-size: 24px; font-weight: 700; {c}; border-radius: 999px; padding: 8px 22px">{n} / 10</div>
</div>"""

def objeto(k, arriba=10, abajo=-16, encaje='center bottom', oscuro=False):
    """El objeto de arcilla ocupa todo el hueco que dejan los textos, a sangre por los lados. Sin imagen todavía, la cifra de la diapositiva."""
    if k in IMG: return f'<div aria-hidden="true" style="flex: 1 1 0; min-height: 0; margin: {arriba}px -64px {abajo}px; position: relative"><img src="{IMG[k]}" alt="" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: contain; object-position: {encaje}"></div>'
    t = CIFRA[k]; px = 300 if len(t) <= 3 else 230 if len(t) <= 6 else 168
    return f'<div aria-hidden="true" style="flex: 1 1 0; min-height: 0; display: flex; align-items: center; justify-content: center; font-size: {px}px; line-height: 1; font-weight: 900; letter-spacing: -0.04em; color: {"rgba(255,255,255,0.14)" if oscuro else "rgba(107,33,168,0.16)"}">{t}</div>'

def clara(n, etiqueta, h1, cuerpo, rotulo, regla, estudio, cita, icono='check', nota='', h1px=96):
    k = f'{n:02d}'
    ic = f'<div aria-hidden="true" style="flex: none; width: 68px; height: 68px; border-radius: 18px; background: {V}; display: flex; align-items: center; justify-content: center">{CHECK(42, "#FFFFFF")}</div>' if icono == 'check' else f'<div aria-hidden="true" style="flex: none; width: 68px; height: 68px; border-radius: 18px; background: {V}; color: #FFFFFF; display: flex; align-items: center; justify-content: center; font-size: 40px; font-weight: 900">{icono}</div>'
    izq = f'<span style="font-size: 22px; font-weight: 700; color: #5B4B6E">{cita}</span>'
    nt = f'<div style="margin-top: 12px; font-size: 24px; line-height: 1.3; font-weight: 700; color: {V2}">{nota}</div>' if nota else ''
    return f"""<div style="{RAIZ(FONDO.get(k, LILA), TINTA)}">
{cabecera(n)}
<div style="margin-top: 44px; align-self: flex-start; font-size: 24px; font-weight: 800; letter-spacing: 0.14em; color: #FFFFFF; background: {V}; border-radius: 999px; padding: 10px 24px; position: relative">{etiqueta}</div>
<h1 style="margin: 26px 0 0; font-size: {h1px}px; line-height: 1.0; font-weight: 900; letter-spacing: -0.03em; position: relative">{h1}</h1>
<p style="margin: 26px 0 0; font-size: 36px; line-height: 1.3; font-weight: 500; color: #2B2540; position: relative">{cuerpo}</p>
{objeto(k)}
<div style="background: #FFFFFF; border-radius: 36px; padding: 28px 34px 26px; display: flex; flex-direction: column; box-shadow: 0 24px 50px -30px rgba(63,16,112,0.55); position: relative">
<div style="display: flex; align-items: center; gap: 24px">{ic}
<div style="display: flex; flex-direction: column; gap: 6px"><div style="font-size: 21px; font-weight: 800; letter-spacing: 0.14em; color: {V}">{rotulo}</div><div style="font-size: 42px; line-height: 1.1; font-weight: 800; letter-spacing: -0.015em">{regla}</div></div>
</div>
<p style="margin: 16px 0 0; font-size: 28px; line-height: 1.32; font-weight: 500; color: #3A3550">{estudio}</p>{nt}
</div>
<div style="display: flex; align-items: center; justify-content: space-between; gap: 12px; margin-top: 18px; font-size: 26px; font-weight: 700; color: {V2}; position: relative">{izq}<span style="display: flex; align-items: center; gap: 12px">Desliza{FLECHA(V2)}</span></div>
</div>"""

S = {}
S['Main'] = ('Portada: ganar músculo después de los 50', f"""<div style="{RAIZ(FONDO.get('01', V), '#FFFFFF')}">
{ANILLO}
{cabecera(1, True)}
<div style="margin-top: 56px; align-self: flex-start; font-size: 24px; font-weight: 800; letter-spacing: 0.14em; color: {V2}; background: {LILA}; border-radius: 999px; padding: 10px 24px; position: relative">LO QUE NADIE TE EXPLICA</div>
<h1 style="margin: 30px 0 0; font-size: 100px; line-height: 1.0; font-weight: 900; letter-spacing: -0.03em; position: relative">Ganar músculo<br>después de los 50.</h1>
<div style="margin-top: 26px; align-self: flex-start; font-size: 92px; line-height: 1.0; font-weight: 900; letter-spacing: -0.03em; color: {V2}; background: {LILA}; border-radius: 28px; padding: 14px 30px 20px; box-shadow: 10px 12px 0 {V2}; position: relative">¿No es el peso?</div>
<p style="margin: 44px 0 0; font-size: 38px; line-height: 1.3; font-weight: 500; color: #F1E8FC; position: relative">Qué hay de cierto, qué es falso<br>y qué peso poner en tus series.</p>
{objeto('01', 0, -8, oscuro=True)}
<div style="display: flex; align-items: center; justify-content: space-between; font-size: 26px; font-weight: 700; color: {LILA}; position: relative"><span>El peso · El esfuerzo · Las series · Progresar</span><span style="display: flex; align-items: center; gap: 12px">Desliza{FLECHA(LILA)}</span></div>
</div>""")
S['02-edad'] = ('¿A mi edad todavía se gana músculo?', clara(2, 'LA PREGUNTA DE FONDO', '¿A mi edad<br>se gana músculo?', 'Sí, y está medido. Un metaanálisis reunió 49 trabajos<br>con 1.328 personas de 50 a 83 años que no entrenaban.', 'DESPUÉS DE UNAS VEINTE SEMANAS DE PESAS', 'Algo más de un kilo<br>de masa magra, de media.', 'Es el cambio de antes a después, no la diferencia con un grupo<br>que no entrenaba. Entrenaban, de media, al 75 % de su máximo.', 'Peterson y cols. · Med Sci Sports Exerc · 2011', icono='+'))
S['03-peso'] = ('¿Entonces es verdad que no es el peso?', clara(3, '¿ES VERDAD QUE NO ES EL PESO?', 'Para el músculo,<br>en buena parte sí', 'Con cada serie hasta el fallo, la masa muscular crece<br>de forma parecida con cargas altas y con cargas bajas.', 'EN 56 PERSONAS MAYORES, DOCE SEMANAS', 'Al 80 % o al 20 % de su máximo:<br>el muslo creció de forma similar.', 'Lo dicen también dos metaanálisis, el mayor con 28 estudios<br>y más de 700 adultos sanos.', 'Van Roie y cols. 2013 · Lopez y cols. 2021', icono='='))
S['04-precio'] = ('¿A qué precio? De ochenta a cien repeticiones', clara(4, '¿A QUÉ PRECIO?', 'De ochenta a cien<br>repeticiones', 'El grupo del 80 % hacía dos series de diez a quince.<br>El del 20 %, una sola serie de ochenta a cien, hasta el fallo.', 'ES COMO FREGAR UNA SARTÉN QUEMADA', 'Fuerte diez veces<br>o suave cien veces.', 'La sartén acaba limpia igual. Lo que no funciona<br>es pasar el estropajo suave diez veces.', 'Van Roie y cols. · Exp Gerontol · 2013', icono='!'))
S['05-fuerza'] = ('Lo que nadie te explica: la fuerza sí depende de la carga', clara(5, 'LO QUE NADIE TE EXPLICA · 1', 'La fuerza sí<br>depende de la carga', 'En esos mismos estudios, quien entrenaba con cargas<br>altas ganaba más fuerza máxima. También en el ensayo<br>de las personas mayores.', 'MI CRITERIO: PASADOS LOS CINCUENTA', 'Te levanta de la silla y te sube<br>las escaleras con la compra.', 'El esfuerzo decide cuánto músculo ganas.<br>La carga decide cuánta fuerza.', 'Lopez y cols. 2021 · Schoenfeld y cols. 2017', h1px=90))
S['06-anos'] = ('Lo que nadie te explica: qué queda con los años', clara(6, 'LO QUE NADIE TE EXPLICA · 2', '¿Qué queda<br>con los años?', 'En Dinamarca, 451 personas de 66 años de media.<br>Un año de cargas altas, un año de gomas y peso<br>corporal, o seguir con su vida.', 'CUATRO AÑOS DESPUÉS DE EMPEZAR', 'Las cargas altas conservaban<br>la fuerza de piernas del primer día.', 'El grupo que no entrenó la había perdido, y el de intensidad<br>moderada se quedó a medio camino. Solo el de cargas altas<br>entrenaba en un gimnasio con supervisión.', 'Bloch-Ibenfeldt y cols. · BMJ Open Sport Exerc Med · 2024'))
S['07-mitad'] = ('Lo que nadie te explica: cuando eliges tú, eliges poco', clara(7, 'LO QUE NADIE TE EXPLICA · 3', 'Cuando eliges tú,<br>eliges poco', 'Se ha medido en 18 estudios con 368 personas sanas:<br>de media, la gente escoge más o menos la mitad<br>de su máximo.', 'A QUIEN EMPIEZA LE PUEDE BASTAR', 'El problema es quedarse<br>ahí durante meses.', 'Eso ya es criterio mío. Y da casi igual la edad o la experiencia.', 'Steele y cols. · Sports Med · 2022', icono='!'))
S['08-pasos'] = ('¿Y qué peso pongo? Cuatro pasos', clara(8, '¿Y QUÉ PESO PONGO?', 'Cuatro pasos', 'Uno: un peso con el que te salgan<br>entre seis y doce repeticiones.<br>Dos: una o dos en la recámara (mi criterio).', 'TRES Y CUATRO', 'Dos o tres series, dos o tres días.<br>Y sube el peso al llegar a doce.', 'Sube cuando te salgan doce repeticiones en todas las series.<br>Entonces vuelve a empezar desde seis u ocho.', 'Bloch-Ibenfeldt 2024 · Peterson 2011'))
S['09-proteina'] = ('¿Y la proteína? Suma, pero poco', clara(9, '¿Y LA PROTEÍNA?', 'Suma,<br>pero poco', 'En 49 ensayos con más de 1.800 personas, añadir proteína<br>dio de media un tercio de kilo más de masa magra.', 'LA PARTE DE MÉDICO', 'Entrenar fuerza es seguro<br>para la mayoría.', 'Consulta antes de empezar si tienes una enfermedad<br>del corazón, del riñón o diabetes.', 'Morton y cols. 2018 · Riebe y cols. 2015', icono='+', nota='Un dolor agudo en una articulación es motivo para parar<br>y que te lo miren.'))
S['10-guia'] = ('El vídeo completo, el domingo a las 17:00 en YouTube', f"""<div style="{RAIZ(FONDO.get('10', V), '#FFFFFF')}">
{ANILLO}
{cabecera(10, True)}
<div style="margin-top: 44px; align-self: flex-start; font-size: 24px; font-weight: 800; letter-spacing: 0.14em; color: {V2}; background: {LILA}; border-radius: 999px; padding: 10px 24px; position: relative">NUEVO VÍDEO · YOUTUBE</div>
<h1 style="margin: 26px 0 0; font-size: 88px; line-height: 1.0; font-weight: 900; letter-spacing: -0.03em; position: relative">El domingo<br>a las 17:00,<br>el vídeo completo</h1>
<p style="margin: 26px 0 0; font-size: 34px; line-height: 1.3; font-weight: 500; color: #F1E8FC; position: relative">«Ganar músculo después de los 50:<br>lo que nadie te explica».<br>Domingo 24 de enero, en YouTube.</p>
{objeto('10', 6, -10, oscuro=True)}
<div style="background: #FFFFFF; color: {TINTA}; border-radius: 36px; padding: 30px 34px 28px; display: flex; flex-direction: column; box-shadow: 10px 12px 0 {V2}; position: relative">
<div style="display: flex; align-items: center; gap: 24px"><div aria-hidden="true" style="flex: none; width: 68px; height: 68px; border-radius: 18px; background: {V}; display: flex; align-items: center; justify-content: center"><svg width="40" height="40" viewBox="0 0 24 24" fill="#FFFFFF"><path d="M8 5.5v13a1 1 0 0 0 1.53.85l10.4-6.5a1 1 0 0 0 0-1.7L9.53 4.65A1 1 0 0 0 8 5.5z"/></svg></div>
<div style="display: flex; flex-direction: column; gap: 6px"><div style="font-size: 21px; font-weight: 800; letter-spacing: 0.14em; color: {V}">PARA VERLO</div><div style="font-size: 50px; line-height: 1.08; font-weight: 800; letter-spacing: -0.015em">El enlace está en mi perfil.</div></div>
</div>
<p style="margin: 16px 0 0; font-size: 28px; line-height: 1.32; font-weight: 500; color: #3A3550">La guía gratuita está en la descripción del vídeo.</p>
</div>
<div style="display: flex; align-items: center; justify-content: space-between; margin-top: 30px; font-size: 26px; font-weight: 700; color: {LILA}; position: relative"><span>#FuerzaBasadaEnEvidencia</span><span>YouTube · @FuerzaBasadaEnEvidencia</span></div>
</div>""")

def escribe():
    for k, (t, raiz) in S.items(): open(P + k + '.dc.html', 'w', encoding='utf-8').write(doc(t, raiz))
    print('escritas', len(S))

async def ver():
    from playwright.async_api import async_playwright
    f = base64.b64encode(open('/home/claude/fbe-web/img/archivo.woff2', 'rb').read()).decode(); os.makedirs(AQUI + '/png', exist_ok=True)
    nombres = list(S)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for i, k in enumerate(nombres, 1):
            h = open(P + k + '.dc.html', encoding='utf-8').read(); raiz = re.search(r'</helmet>\n(.*)\n</x-dc>', h, re.S).group(1)
            raiz = raiz.replace(LOBO_B, 'file://' + AQUI + '/assets/lobo-blanco.svg').replace(LOBO_M, 'file://' + AQUI + '/assets/lobo-morado.svg')
            for kk, u in IMG.items(): raiz = raiz.replace(u, 'file://' + AQUI + f'/teselas/car-{kk}.webp')
            tmp = f'{AQUI}/png/{i:02d}.html'; open(tmp, 'w', encoding='utf-8').write(f'<!doctype html><meta charset="utf-8"><style>@font-face{{font-family:Archivo;src:url(data:font/woff2;base64,{f}) format("woff2");font-weight:100 900}}body{{margin:0}}</style>{raiz}')
            await pg.goto('file://' + tmp); await pg.evaluate('document.fonts.ready')
            av = await pg.evaluate('''() => { const R = document.body.firstElementChild, r = R.getBoundingClientRect(), o = []; for (const e of R.querySelectorAll('h1,p,div,span')) { if (!e.textContent.trim() || e.getAttribute('aria-hidden')) continue; const b = e.getBoundingClientRect(); if (!b.width) continue; if (b.right > r.right - 60 + .5 && e.children.length < 3 && getComputedStyle(e).position !== 'absolute') o.push('ancho ' + Math.round(b.right) + ': ' + e.textContent.trim().slice(0, 40)); if (b.bottom > r.bottom - 50) o.push('alto ' + Math.round(b.bottom) + ': ' + e.textContent.trim().slice(0, 40)); }
              const c = R.querySelector('[style*="border-radius: 36px"]'); if (c) { const cb = c.getBoundingClientRect(); for (const e of c.querySelectorAll('p,div')) { const b = e.getBoundingClientRect(); if (b.right > cb.right - 30) o.push('tarjeta ' + Math.round(b.right - cb.right + 34) + ': ' + e.textContent.trim().slice(0, 40)); } }
              const im = R.querySelector('img[style*="object-fit"]'); if (im) { const b = im.getBoundingClientRect(); o.push('objeto ' + Math.round(b.width) + 'x' + Math.round(b.height)); } return [...new Set(o)]; }''')
            print(f'{i:02d} {k}:', ' | '.join(av))
            await pg.screenshot(path=f'{AQUI}/png/{i:02d}.png'); os.remove(tmp)
        await b.close()

if __name__ == '__main__':
    escribe()
    if len(sys.argv) > 1: asyncio.run(ver())
