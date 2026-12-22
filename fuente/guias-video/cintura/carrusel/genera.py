#!/usr/bin/env python3
"""Las diez diapositivas del carrusel «Por qué te sale barriga a partir de los 40» (vídeo del 17/1/2027) (.dc.html del lienzo de Design) y vista previa local.
python3 genera.py          -> escribe las diez de project/*.dc.html, con el objeto de arcilla de cada una (si aún no hay imagen, una cifra grande en su hueco)
python3 genera.py ver      -> además, png/NN.png de las diez con las letras reales y aviso de lo que se sale."""
import asyncio, base64, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); P = AQUI + '/project/'
LOBO_B = '/_blob/73772083d01634c83da5ff709b740794'; LOBO_M = '/_blob/d1b4c4df92c3a6c79f8d8d92656eef32'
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
CIFRA = {'01': '40', '02': '6.421', '03': '1,5 kg', '04': '2', '05': '102 · 88', '06': '½', '07': '6 semanas', '08': '150 min', '09': '6 %', '10': 'PDF'}
# AJUSTES: retoques por lamina (hueco del objeto, linea del titular que lleva el rotulador). Ver lam2.py.
AJUSTES = {}
import lam2
lam2.conf(LOBO_B, LOBO_M, IMG, FONDO, CIFRA, 'cinta', AJUSTES)
clara, portada, cierre = lam2.clara, lam2.portada, lam2.cierre

S = {}
S['Main'] = ('Portada: barriga a partir de los 40', portada('POR QUÉ SALE Y CÓMO BAJARLA', 'Barriga a partir<br>de los 40.', 116, 'No es el metabolismo.', 76, 'Tres cosas la bajan.<br>Los abdominales no están en la lista.', 'La cinta · El aeróbico · La fuerza · La comida'))
S['02-metabolismo'] = ('Por qué sale: el metabolismo no se te ha parado', clara(2, 'POR QUÉ SALE', 'El metabolismo<br>no se te ha parado', 'Midieron cuánta energía gastaban en su vida normal<br>6.421 personas de 29 países, de 8 días a 95 años.', 'ENTRE LOS 20 Y LOS 60 AÑOS', 'El gasto se mantiene<br>estable.', 'A igualdad de peso y de masa magra, que es sobre todo músculo.<br>Empieza a bajar pasados los sesenta.', 'Pontzer y cols. · Science · 2021', icono='='))
S['03-cajon'] = ('De dónde sale: los kilos llegan despacio', clara(3, 'DE DÓNDE SALE', 'Los kilos<br>llegan despacio', 'Es como el cajón de los trastos de la cocina.<br>Nadie lo llena en un día, y un día deja de cerrar.', 'DE MEDIA, EN ADULTOS SIN OBESIDAD', 'Kilo y medio más<br>cada cuatro años.', 'En más de 120.000 adultos estadounidenses. Se asociaba con cambios<br>pequeños en la comida, el movimiento, el sueño y las horas de tele.', 'Mozaffarian y cols. · N Engl J Med · 2011', icono='+'))
S['04-grasas'] = ('Cuál preocupa: hay dos grasas distintas', clara(4, 'CUÁL PREOCUPA', 'Hay dos grasas<br>distintas', 'La subcutánea, debajo de la piel, la puedes pellizcar.<br>La visceral es la de dentro, y esa no se pellizca.', 'CON LA EDAD', 'La grasa va más al abdomen,<br>y sobre todo a la visceral.', 'Puede pasar aunque tu peso siga igual. En 3.001 personas de unos<br>50 años, las dos se asociaban con peor tensión, azúcar<br>y triglicéridos, pero la visceral con más fuerza.', 'Kuk y cols. 2009 · Fox y cols. 2007', icono='2'))
S['05-cinta'] = ('Cómo se mide: la cinta, a media altura', clara(5, 'CÓMO SE MIDE', 'La cinta,<br>a media altura', 'De pie, entre la última costilla y el hueso de la cadera.<br>Recta, sin apretar y sin meter barriga.', 'LOS CORTES DE LAS GUÍAS', '102 cm en hombres<br>y 88 cm en mujeres.', 'Esos cortes salen de población blanca,<br>y sirven de aviso, no de diagnóstico.', 'Ross y cols. · Nat Rev Endocrinol · 2020', nota='Y siempre en el mismo sitio.'))
S['06-mitad'] = ('Una regla más fácil: la mitad de tu altura', clara(6, 'UNA REGLA MÁS FÁCIL', 'La mitad<br>de tu altura', 'Que tu cintura mida menos<br>de la mitad de tu altura.', 'POR CADA 10 CM MÁS DE CINTURA', 'Un 11 % más de riesgo<br>de muerte.', 'Se asociaban en 72 estudios, con dos millones y medio<br>de personas. Y eso pesaras lo que pesaras.', 'Browning y cols. 2010 · Jayedi y cols. · BMJ · 2020', icono='!', nota='Si pasas de los cortes, pide que te miren la tensión,<br>el azúcar en ayunas, los triglicéridos y el colesterol HDL.'))
S['07-abdominales'] = ('¿Y los abdominales? No están en la lista', clara(7, '¿Y LOS ABDOMINALES?', 'No están<br>en la lista', '24 adultos sedentarios hicieron siete ejercicios<br>de abdominales, cinco días por semana, seis semanas.', 'RESULTADO', 'La grasa del abdomen<br>y la cintura no cambiaron.', 'Tenían unos abdominales más resistentes debajo de la misma grasa.<br>Mi criterio: te dan un abdomen más fuerte, pero yo no contaría<br>con ellos para bajar la cintura.', 'Vispute y cols. · J Strength Cond Res · 2011', icono='='))
S['08-baja'] = ('Qué la baja: aeróbico, fuerza y comer algo menos', clara(8, 'QUÉ LA BAJA', 'Aeróbico, fuerza<br>y comer algo menos', 'Andar rápido, bici o correr: por cada media hora más<br>a la semana, medio centímetro menos de cintura.', 'CON 150 MINUTOS A LA SEMANA', 'La bajada ya era relevante<br>para la salud.', '116 ensayos, casi 7.000 adultos con sobrepeso u obesidad. La fuerza<br>redujo la grasa corporal, y también la visceral, en adultos sanos.', 'Jayedi y cols. 2024 · Wewege y cols. 2022', nota='Y la comida: calcular a ojo lo que comemos se nos da mal.'))
S['09-bascula'] = ('Un dato que engaña: la báscula puede no moverse', clara(9, 'UN DATO QUE ENGAÑA', 'La báscula puede<br>no moverse', 'Y la grasa de dentro estar bajando. Para la barriga,<br>la cinta métrica te dice más que la báscula.', 'EL EJERCICIO, INCLUSO SIN PERDER PESO', 'Bajó la grasa visceral<br>un 6 %.', 'En 117 estudios con pruebas de imagen, en personas con sobrepeso<br>u obesidad. La dieta movió más la báscula.', 'Verheggen y cols. · Obes Rev · 2016', icono='!', nota='Una barriga que crece en pocas semanas, que duele o que viene<br>con pérdida de peso es otra cosa, y se consulta.'))
S['10-guia'] = ('El vídeo completo, el domingo a las 17:00 en YouTube', cierre('«Por qué te sale barriga a partir<br>de los 40 y cómo bajarla».<br>Domingo 17 de enero, en YouTube.'))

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
