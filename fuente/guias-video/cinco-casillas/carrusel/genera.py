#!/usr/bin/env python3
"""Diapositivas 2 a 10 del carrusel «Las cinco casillas a los 50» (.dc.html del lienzo de Design) y vista previa local.
python3 genera.py          -> escribe las diez de project/*.dc.html, con el objeto de arcilla de cada una
python3 genera.py ver      -> además, png/NN.png de las diez con las letras reales y aviso de lo que se sale."""
import asyncio, base64, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); P = AQUI + '/project/'
LOBO_B = '/_blob/88c1fd652abbd6afb12a19d5f71a5817'; LOBO_M = '/_blob/43576f8c1135069b06dd894e30b32e05'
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

IMG = {'01': '/_blob/9ea80af86c0a665d642b05dc8bbf0c11', '02': '/_blob/525769af7cdff9bb9c560a0b3e45f6dc', '03': '/_blob/ba5ca6241c185a418a0904a9572e3c6b', '04': '/_blob/5e89e4c418d0178ced19c5fe7b19799a', '05': '/_blob/12936d0ebed0fa3e8329ce060ede84bc',
       '06': '/_blob/0a024a93f26d11849ff2dad37cb9d79e', '07': '/_blob/5f000995a6b0fe7360fa567246f48a35', '08': '/_blob/6b547ff2f61235f35064cc2cedd49bb2', '09': '/_blob/dc80f52c4f341856d005e6736e89e058', '10': '/_blob/9254720dff7605cc6bfa4dbb469510ea'}
FONDO = {k: v['fondo'] for k, v in json.load(open(AQUI + '/teselas/datos.json')).items()}
# AJUSTES: retoques por lamina (hueco del objeto, linea del titular que lleva el rotulador). Ver lam2.py.
AJUSTES = {}
import lam2
lam2.conf(LOBO_B, LOBO_M, IMG, FONDO, {}, 'casillas', AJUSTES)
clara, portada, cierre = lam2.clara, lam2.portada, lam2.cierre

S = {}
S['Main'] = ('Portada: a los 50, cinco casillas', portada('CINCO PRUEBAS A LOS 50', 'A los 50,<br>cinco casillas.', 116, '¿Cuántas marcas?', 92, 'Cuatro las mides hoy en casa.<br>La quinta necesita un aparato.', 'Una pierna · La silla · El suelo · El paso · La mano'))
S['02-dato'] = ('El dato: tres gestos a los 53 años', clara(2, 'EL ESTUDIO', 'Tres gestos<br>a los 53 años', 'A casi 3.000 británicos les midieron en casa<br>la fuerza de la mano, levantarse de una silla<br>y aguantar a una pierna.', 'TRECE AÑOS DESPUÉS', 'Esos gestos se asociaban<br>con quién seguía vivo.', 'La quinta parte con peores resultados tenía entre tres y cuatro<br>veces más riesgo de haber muerto que la quinta parte con mejores.', 'Cooper y cols. · BMJ · 2014', icono='13'))
S['03-pierna'] = ('Casilla 1: diez segundos a una pierna', clara(3, 'CASILLA 1 DE 5', 'Diez segundos<br>a una pierna', 'Descalzo y cerca de una pared. Brazos pegados<br>al cuerpo y la vista al frente.', 'SE MARCA SI…', 'Aguantas sin agarrarte<br>y sin apoyar el pie.', 'En una clínica de Río, una de cada cinco personas de 51 a 75<br>años no llegó. No llegar se asoció con más riesgo de muerte.', 'Araujo y cols. · Br J Sports Med · 2022'))
S['04-silla'] = ('Casilla 2: la silla', clara(4, 'CASILLA 2 DE 5', 'Cinco veces,<br>sin manos', 'Silla sin brazos, pegada a la pared.<br>Brazos cruzados sobre el pecho.<br>Lo más rápido que puedas con seguridad.', 'SE MARCA SI…', 'Lo haces en menos<br>de quince segundos.', 'Pasar de quince segundos es la señal de fuerza baja del consenso<br>europeo, pensada para mayores. A los cincuenta es un mínimo.', 'Cruz-Jentoft y cols. · Age Ageing · 2019'))
S['05-suelo'] = ('Casilla 3: el suelo', clara(5, 'CASILLA 3 DE 5', 'Al suelo<br>y de pie', 'Siéntate y vuelve a ponerte de pie. Empiezas con diez<br>puntos. Cada mano o rodilla que apoyas resta uno.', 'SE MARCA CON… (MI CRITERIO)', 'Ocho puntos o más.', 'En 4.282 adultos de 46 a 75 años, murió menos del 4 % de los que<br>sacaron un diez y el 42 % de los que sacaron cuatro o menos.', 'Araújo y cols. · Eur J Prev Cardiol · 2026', nota='Con prótesis o una rodilla que duele, en blanco.'))
S['06-paso'] = ('Casilla 4: el paso', clara(6, 'CASILLA 4 DE 5', 'Diez minutos<br>a paso ligero', 'El de quien ve que se le escapa el autobús.', 'SE MARCA SI… (MI CRITERIO)', 'Aguantas los diez<br>minutos seguidos.', 'En más de 400.000 adultos, el paso lento se asoció con más riesgo<br>de muerte que el ligero. El paso lo decía cada persona.', 'Yates y cols. · Eur Heart J · 2017'))
S['07-mano'] = ('Casilla 5: la mano', clara(7, 'CASILLA 5 DE 5', 'La fuerza<br>de la mano', 'Se mide con un dinamómetro: lo aprietas y te da<br>los kilos. Sin aparato, la casilla en blanco.', 'SEÑAL DE ALARMA', 'Menos de 27 kg en hombres<br>y de 16 kg en mujeres.', 'Corte del consenso europeo, pensado también para mayores.<br>No vale marcarla porque abres bien los botes de garbanzos.', 'Leong y cols. · Lancet · 2015 · Cruz-Jentoft y cols. · 2019', icono='!'))
S['08-plan'] = ('Si te falta alguna: no vas tarde', clara(8, 'SI TE FALTA ALGUNA', 'No vas<br>tarde', 'La silla mejora entrenando fuerza.<br>El equilibrio se entrena.<br>Levantarse del suelo se aprende practicándolo.', 'CON MIS ATLETAS DE CINCUENTA Y TANTOS', 'Dos días de fuerza<br>a la semana.', 'A las doce semanas repetimos las pruebas. Casi todos los ensayos<br>son en mayores de sesenta: el dato para los cincuenta no lo tengo.', 'Liu y Latham 2009 · Lesinski 2015 · Seeley 2026', icono='2'))
S['09-medico'] = ('Ojo al verbo: se asocia', clara(9, 'OJO AL VERBO', 'Se asocia', 'Nadie ha demostrado que marcar una casilla que hoy<br>no marcas te alargue la vida. Garantía no hay,<br>y no te la voy a prometer.', 'LA PARTE DE MÉDICO', 'No se hacen con mareo, con dolor<br>ni después de una caída reciente.', 'Y se consulta antes de entrenar por tu cuenta si pierdes fuerza<br>en pocas semanas, te caes sin un motivo claro o dejas de poder<br>hacer algo que hace seis meses hacías sin pensar.', 'Información general, no una valoración individual', icono='+'))
S['10-guia'] = ('El vídeo completo, el domingo a las 17:00 en YouTube', cierre('«Si a los 50 puedes hacer estas 5 cosas,<br>envejeces bien».<br>Domingo 10 de enero, en YouTube.'))

def escribe():
    for k, (t, raiz) in S.items(): open(P + k + '.dc.html', 'w', encoding='utf-8').write(doc(t, raiz))
    print('escritas', len(S))

async def ver():
    from playwright.async_api import async_playwright
    f = base64.b64encode(open('/home/claude/pelayoplcoaching/fbe-web/img/archivo.woff2', 'rb').read()).decode(); os.makedirs(AQUI + '/png', exist_ok=True)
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
