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
# AJUSTES: retoques por lamina (hueco del objeto, linea del titular que lleva el rotulador). Ver lam2.py.
AJUSTES = {}
import lam2
lam2.conf(LOBO_B, LOBO_M, IMG, FONDO, CIFRA, 'gotas', AJUSTES)
clara, portada, cierre = lam2.clara, lam2.portada, lam2.cierre

S = {}
S['Main'] = ('Portada: testosterona después de los 40', portada('QUÉ LA SUBE Y QUÉ ES HUMO', 'Testosterona<br>después de los 40.', 100, '¿Qué la sube?', 92, 'Qué es humo, qué la sube de verdad<br>y cuándo pedir la analítica.', 'El gimnasio · El bote · El peso · El sueño'))
S['02-goteo'] = ('¿Cuánto baja de verdad con los años?', clara(2, '¿CUÁNTO BAJA CON LOS AÑOS?', 'Menos de lo que<br>sugiere el anuncio', 'Un estudio de Massachusetts siguió a más de 1.100<br>hombres de 40 a 70 años durante siete a diez años.', 'LA TESTOSTERONA TOTAL, DE MEDIA', 'Un 1,6 % al año.', 'Es como un depósito con un goteo pequeño: de un año para otro<br>no lo notas, y a los veinte años sí. Es una media: los sanos y sin<br>obesidad tenían varias de estas hormonas un 10 a 15 % más altas.', 'Feldman y cols. · J Clin Endocrinol Metab · 2002', icono='−', h1px=92))
S['03-gimnasio'] = ('¿Y entrenar la sube?', clara(3, '¿Y ENTRENAR LA SUBE?', 'Entrenar<br>no la sube', 'Un metaanálisis reunió once ensayos: 421 hombres sanos<br>y poco activos, de 19 a 75 años, unas doce semanas.', 'EL EFECTO SOBRE LA TESTOSTERONA EN REPOSO', 'Cero. Y daba igual la edad.', 'Con un matiz: eran hombres con la testosterona normal.<br>Y tampoco lo necesita para darte músculo y fuerza.', 'Potter y cols. · J Strength Cond Res · 2021', icono='='))
S['04-botes'] = ('¿Qué llevan esos potenciadores?', clara(4, '¿QUÉ LLEVAN ESOS POTENCIADORES?', 'Seis de cada diez,<br>sin un solo estudio', 'Analizaron los cincuenta primeros productos de Google.<br>Nueve de cada diez prometían subir la testosterona.', 'BUSCARON ESTUDIOS EN HOMBRES', 'De seis de cada diez<br>no había ni uno.', 'Uno de cada cuatro tenía algún dato a favor, y más de la mitad<br>de esos tenía también datos en contra. Uno de cada diez<br>tenía datos de que la bajaba.', 'Clemesha y cols. · World J Mens Health · 2020', icono='!', h1px=92))
S['05-tongkat'] = ('«A mi cuñado el tongkat ali le funciona»', clara(5, '«A MI CUÑADO EL TONGKAT ALI LE FUNCIONA»', 'Es de los<br>mejor parados', 'Tiene un metaanálisis a favor, con cinco ensayos<br>y 232 hombres. Ahora su letra pequeña.', 'SIETE DE LOS NUEVE ESTUDIOS REVISADOS', 'Usaban el mismo<br>extracto comercial.', 'En el ensayo con más participantes, hombres de 50 a 70 años<br>con la testosterona baja: a las doce semanas, en torno a un 10 %<br>más alta. Seguían en cifras bajas.', 'Leisegang y cols. · Medicina (Kaunas) · 2022', icono='!', nota='Mi criterio: con estos datos, yo no me gastaría el dinero en ninguno.'))
S['06-peso'] = ('Lo que sube: el peso, si te sobra', clara(6, 'LO QUE SUBE · 1', 'El peso,<br>si te sobra', 'Un metaanálisis juntó 24 estudios en los que hombres<br>con obesidad perdían peso, con dieta o con cirugía.', 'LA TESTOSTERONA SUBIÓ', 'Cuanto más peso perdían,<br>más subía.', 'Con un matiz: eran hombres con obesidad.<br>Si estás en tu peso, esto no va contigo.', 'Corona y cols. · Eur J Endocrinol · 2013', icono='+'))
S['07-sueno'] = ('Lo que sube: dormir poco te la quita', clara(7, 'LO QUE SUBE · 2', 'Dormir poco<br>te la quita', 'A diez hombres sanos de 24 años de media los tuvieron<br>una semana durmiendo cinco horas por noche.', 'SU TESTOSTERONA DURANTE EL DÍA', 'Bajó entre un 10 y un 15 %.', 'Eran diez sujetos, jóvenes, y una sola semana. Enseña que<br>dormir poco te la quita, no que dormir de más te la suba.', 'Leproult y Van Cauter · JAMA · 2011', icono='−'))
S['08-analitica'] = ('¿Cuándo tiene sentido pedir la analítica?', clara(8, 'LA PARTE DE MÉDICO', '¿Cuándo pedir<br>la analítica?', 'Los únicos síntomas que formaban un cuadro propio<br>eran tres, y los tres sexuales. Estar cansado,<br>por sí solo, no señala a la testosterona.', 'EL DIAGNÓSTICO PIDE DOS COSAS A LA VEZ', 'Síntomas compatibles y una<br>testosterona baja, clara y repetida.', 'La analítica se hace por la mañana y en ayunas,<br>y si sale baja se repite otro día.', 'Wu y cols. 2010 · Bhasin y cols. 2018'))
S['09-dos-de-cien'] = ('¿A cuántos les pasa? A dos de cada cien', clara(9, '¿A CUÁNTOS LES PASA?', 'A dos de<br>cada cien', 'Con criterios así de estrictos, en casi tres mil<br>hombres europeos de 40 a 79 años.', 'SIN SÍNTOMAS Y SIN DOS ANALÍTICAS BAJAS', 'No hay déficit que tratar.', 'Si hay diagnóstico, hay tratamiento con testosterona,<br>y lo pauta y lo vigila tu médico.', 'Tajar y cols. · J Clin Endocrinol Metab · 2012', nota='La que se compra por internet o se consigue en un gimnasio<br>no es ese tratamiento.'))
S['10-video'] = ('El vídeo completo, el domingo a las 17:00 en YouTube', cierre('«Testosterona después de los 40:<br>qué la sube y qué es humo».<br>Domingo 31 de enero, en YouTube.'))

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
            av = await pg.evaluate('''() => { const R = document.body.firstElementChild, r = R.getBoundingClientRect(), o = []; for (const e of R.querySelectorAll('h1,p,div,span')) { if (!e.textContent.trim() || e.getAttribute('aria-hidden')) continue; const b = e.getBoundingClientRect(); if (!b.width) continue; if (b.right > r.right - 60 + .5 && e.children.length < 3 && getComputedStyle(e).position !== 'absolute') o.push('ancho ' + Math.round(b.right) + ': ' + e.textContent.trim().slice(0, 40)); if (b.bottom > r.bottom - 44) o.push('alto ' + Math.round(b.bottom) + ': ' + e.textContent.trim().slice(0, 40)); }
              const c = R.querySelector('[style*="border-radius: 36px"]'); if (c) { const cb = c.getBoundingClientRect(); for (const e of c.querySelectorAll('p,div')) { const b = e.getBoundingClientRect(); if (b.right > cb.right - 30) o.push('tarjeta ' + Math.round(b.right - cb.right + 34) + ': ' + e.textContent.trim().slice(0, 40)); } }
              const im = R.querySelector('img[style*="object-fit"]'); if (im) { const b = im.getBoundingClientRect(); o.push('objeto ' + Math.round(b.width) + 'x' + Math.round(b.height)); } return [...new Set(o)]; }''')
            print(f'{i:02d} {k}:', ' | '.join(av))
            await pg.screenshot(path=f'{AQUI}/png/{i:02d}.png'); os.remove(tmp)
        await b.close()

if __name__ == '__main__':
    escribe()
    if len(sys.argv) > 1: asyncio.run(ver())
