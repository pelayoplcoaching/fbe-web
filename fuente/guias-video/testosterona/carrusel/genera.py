#!/usr/bin/env python3
"""Las diez diapositivas del carrusel «Testosterona después de los 40» (vídeo del 31/1/2027) (.dc.html del lienzo de Design) y vista previa local.
python3 genera.py          -> escribe las diez de project/*.dc.html, con el objeto de arcilla de cada una (si aún no hay imagen, una cifra grande en su hueco)
python3 genera.py ver      -> además, png/NN.png de las diez con las letras reales y aviso de lo que se sale."""
import asyncio, base64, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); P = AQUI + '/project/'
LOBO_B = '/_blob/9f4e5ce2f935ca7fbbc28c51159f9dda'; LOBO_M = '/_blob/2ad2bdc766bc52562b7f52c29eacf66c'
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
CIFRA = {'01': '40', '02': '1,6 %', '03': '0', '04': '6 de 10', '05': '7 de 9', '06': '24', '07': '5 h', '08': '2', '09': '2 %', '10': '17:00'}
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
S['Main'] = ('Portada: testosterona después de los 40', f"""<div style="{RAIZ(FONDO.get('01', V), '#FFFFFF')}">
{ANILLO}
{cabecera(1, True)}
<div style="margin-top: 56px; align-self: flex-start; font-size: 24px; font-weight: 800; letter-spacing: 0.14em; color: {V2}; background: {LILA}; border-radius: 999px; padding: 10px 24px; position: relative">QUÉ LA SUBE Y QUÉ ES HUMO</div>
<h1 style="margin: 30px 0 0; font-size: 100px; line-height: 1.0; font-weight: 900; letter-spacing: -0.03em; position: relative">Testosterona<br>después de los 40.</h1>
<div style="margin-top: 26px; align-self: flex-start; font-size: 92px; line-height: 1.0; font-weight: 900; letter-spacing: -0.03em; color: {V2}; background: {LILA}; border-radius: 28px; padding: 14px 30px 20px; box-shadow: 10px 12px 0 {V2}; position: relative">¿Qué la sube?</div>
<p style="margin: 44px 0 0; font-size: 38px; line-height: 1.3; font-weight: 500; color: #F1E8FC; position: relative">Qué es humo, qué la sube de verdad<br>y cuándo pedir la analítica.</p>
{objeto('01', 0, -8, oscuro=True)}
<div style="display: flex; align-items: center; justify-content: space-between; font-size: 26px; font-weight: 700; color: {LILA}; position: relative"><span>El gimnasio · El bote · El peso · El sueño</span><span style="display: flex; align-items: center; gap: 12px">Desliza{FLECHA(LILA)}</span></div>
</div>""")
S['02-goteo'] = ('¿Cuánto baja de verdad con los años?', clara(2, '¿CUÁNTO BAJA CON LOS AÑOS?', 'Menos de lo que<br>sugiere el anuncio', 'Un estudio de Massachusetts siguió a más de 1.100<br>hombres de 40 a 70 años durante siete a diez años.', 'LA TESTOSTERONA TOTAL, DE MEDIA', 'Un 1,6 % al año.', 'Es como un depósito con un goteo pequeño: de un año para otro<br>no lo notas, y a los veinte años sí. Es una media: los sanos y sin<br>obesidad tenían varias de estas hormonas un 10 a 15 % más altas.', 'Feldman y cols. · J Clin Endocrinol Metab · 2002', icono='−', h1px=92))
S['03-gimnasio'] = ('¿Y entrenar la sube?', clara(3, '¿Y ENTRENAR LA SUBE?', 'Entrenar<br>no la sube', 'Un metaanálisis reunió once ensayos: 421 hombres sanos<br>y poco activos, de 19 a 75 años, unas doce semanas.', 'EL EFECTO SOBRE LA TESTOSTERONA EN REPOSO', 'Cero. Y daba igual la edad.', 'Con un matiz: eran hombres con la testosterona normal.<br>Y tampoco lo necesita para darte músculo y fuerza.', 'Potter y cols. · J Strength Cond Res · 2021', icono='='))
S['04-botes'] = ('¿Qué llevan esos potenciadores?', clara(4, '¿QUÉ LLEVAN ESOS POTENCIADORES?', 'Seis de cada diez,<br>sin un solo estudio', 'Analizaron los cincuenta primeros productos de Google.<br>Nueve de cada diez prometían subir la testosterona.', 'BUSCARON ESTUDIOS EN HOMBRES', 'De seis de cada diez<br>no había ni uno.', 'Uno de cada cuatro tenía algún dato a favor, y más de la mitad<br>de esos tenía también datos en contra. Uno de cada diez<br>tenía datos de que la bajaba.', 'Clemesha y cols. · World J Mens Health · 2020', icono='!', h1px=92))
S['05-tongkat'] = ('«A mi cuñado el tongkat ali le funciona»', clara(5, '«A MI CUÑADO EL TONGKAT ALI LE FUNCIONA»', 'Es de los<br>mejor parados', 'Tiene un metaanálisis a favor, con cinco ensayos<br>y 232 hombres. Ahora su letra pequeña.', 'SIETE DE LOS NUEVE ESTUDIOS REVISADOS', 'Usaban el mismo<br>extracto comercial.', 'En el ensayo con más participantes, hombres de 50 a 70 años<br>con la testosterona baja: a las doce semanas, en torno a un 10 %<br>más alta. Seguían en cifras bajas.', 'Leisegang y cols. · Medicina (Kaunas) · 2022', icono='!', nota='Mi criterio: con estos datos, yo no me gastaría el dinero en ninguno.'))
S['06-peso'] = ('Lo que sube: el peso, si te sobra', clara(6, 'LO QUE SUBE · 1', 'El peso,<br>si te sobra', 'Un metaanálisis juntó 24 estudios en los que hombres<br>con obesidad perdían peso, con dieta o con cirugía.', 'LA TESTOSTERONA SUBIÓ', 'Cuanto más peso perdían,<br>más subía.', 'Con un matiz: eran hombres con obesidad.<br>Si estás en tu peso, esto no va contigo.', 'Corona y cols. · Eur J Endocrinol · 2013', icono='+'))
S['07-sueno'] = ('Lo que sube: dormir poco te la quita', clara(7, 'LO QUE SUBE · 2', 'Dormir poco<br>te la quita', 'A diez hombres sanos de 24 años de media los tuvieron<br>una semana durmiendo cinco horas por noche.', 'SU TESTOSTERONA DURANTE EL DÍA', 'Bajó entre un 10 y un 15 %.', 'Eran diez sujetos, jóvenes, y una sola semana. Enseña que<br>dormir poco te la quita, no que dormir de más te la suba.', 'Leproult y Van Cauter · JAMA · 2011', icono='−'))
S['08-analitica'] = ('¿Cuándo tiene sentido pedir la analítica?', clara(8, 'LA PARTE DE MÉDICO', '¿Cuándo pedir<br>la analítica?', 'Los únicos síntomas que formaban un cuadro propio<br>eran tres, y los tres sexuales. Estar cansado,<br>por sí solo, no señala a la testosterona.', 'EL DIAGNÓSTICO PIDE DOS COSAS A LA VEZ', 'Síntomas compatibles y una<br>testosterona baja, clara y repetida.', 'La analítica se hace por la mañana y en ayunas,<br>y si sale baja se repite otro día.', 'Wu y cols. 2010 · Bhasin y cols. 2018'))
S['09-dos-de-cien'] = ('¿A cuántos les pasa? A dos de cada cien', clara(9, '¿A CUÁNTOS LES PASA?', 'A dos de<br>cada cien', 'Con criterios así de estrictos, en casi tres mil<br>hombres europeos de 40 a 79 años.', 'SIN SÍNTOMAS Y SIN DOS ANALÍTICAS BAJAS', 'No hay déficit que tratar.', 'Si hay diagnóstico, hay tratamiento con testosterona,<br>y lo pauta y lo vigila tu médico.', 'Tajar y cols. · J Clin Endocrinol Metab · 2012', nota='La que se compra por internet o se consigue en un gimnasio<br>no es ese tratamiento.'))
S['10-video'] = ('El vídeo completo, el domingo a las 17:00 en YouTube', f"""<div style="{RAIZ(FONDO.get('10', V), '#FFFFFF')}">
{ANILLO}
{cabecera(10, True)}
<div style="margin-top: 44px; align-self: flex-start; font-size: 24px; font-weight: 800; letter-spacing: 0.14em; color: {V2}; background: {LILA}; border-radius: 999px; padding: 10px 24px; position: relative">NUEVO VÍDEO · YOUTUBE</div>
<h1 style="margin: 26px 0 0; font-size: 88px; line-height: 1.0; font-weight: 900; letter-spacing: -0.03em; position: relative">El domingo<br>a las 17:00,<br>el vídeo completo</h1>
<p style="margin: 26px 0 0; font-size: 34px; line-height: 1.3; font-weight: 500; color: #F1E8FC; position: relative">«Testosterona después de los 40:<br>qué la sube y qué es humo».<br>Domingo 31 de enero, en YouTube.</p>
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
